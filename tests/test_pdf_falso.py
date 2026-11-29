"""Un `.pdf` que non é un PDF de verdade (unha imaxe renomeada, un ficheiro
baleiro ou estragado) rexéitase co aviso de ficheiro danado, sen parar o
resto do lote.

Antes (fallo xa presente na 1.1.2 publicada) PyMuPDF abría unha imaxe, un
SVG ou un HTML renomeados coma documento NON PDF e o programa pechábase
enteiro cun fallo de segmento en `_redactar_fora_do_cropbox`. Por iso todo
o que carga estes ficheiros corre aquí NOUTRO proceso: un fallo de segmento
dá unha proba fallada, non tomba a batería. Datos inventados."""
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import fitz
from PIL import Image

_SRC = str(Path(__file__).resolve().parents[1] / "src")
sys.path.insert(0, _SRC)

TEXTO = "Documento inventado de proba, con texto abondo e sen ningún dato persoal."
AVISOS = {
    "es": "el archivo está dañado o no es del tipo que indica su extensión",
    "gl": "o ficheiro está estragado ou non é do tipo que indica a súa extensión",
}


def _imaxe(formato: str) -> bytes:
    saida = io.BytesIO()
    Image.new("RGB", (120, 60), "white").save(saida, formato)
    return saida.getvalue()


def _pdf_bo() -> bytes:
    documento = fitz.open()
    documento.new_page().insert_text((72, 72), TEXTO, fontsize=10)
    return documento.tobytes()


def _pdf_a_man(paxina: bytes | None, extra: bytes = b"") -> bytes:
    """PDF mínimo cunha estrutura rota (`paxina=None`: sen ningunha páxina)."""
    fillos = b"[]/Count 0" if paxina is None else b"[3 0 R]/Count 1"
    obxecto = b"" if paxina is None else b"3 0 obj" + paxina + b"endobj\n"
    return (b"%PDF-1.7\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids" + fillos
            + b">>endobj\n" + obxecto + extra + b"trailer<</Root 1 0 R>>\n%%EOF\n")


def _non_pdf() -> dict:
    casos = {f"imaxe {f}": _imaxe(f) for f in ("PNG", "JPEG", "TIFF", "BMP", "GIF", "PPM", "WEBP")}
    casos.update({
        "SVG": b'<svg xmlns="http://www.w3.org/2000/svg" width="90" height="40"><text y="20">proba</text></svg>',
        "HTML": b"<html><body><p>proba</p></body></html>",
        "FictionBook": b'<?xml version="1.0"?><FictionBook xmlns="http://www.gribuser.ru/xml/fictionbook/2.0">'
                       b"<body><section><p>proba</p></section></body></FictionBook>",
        "baleiro": b"",
        "texto solto": b"isto non e un pdf\n" * 20,
        "so a cabeceira": b"%PDF-1.7\n",
        "cortado": _pdf_bo()[:200],
        "sen paxinas": _pdf_a_man(None),
        "referencia que non existe": _pdf_a_man(b"<</Type/Page/Parent 2 0 R/MediaBox 99 0 R>>"),
        "paxina sen pai": _pdf_a_man(b"<</Type/Page/Parent 99 0 R>>"),
        "obxecto roto": _pdf_a_man(b"<</Type/Page/Parent 2 0 R/MediaBox 4 0 R>>", b"4 0 obj<< 12 >>endobj\n"),
    })
    return casos


_CARGAR = """
import sys
from anonimizador.lectura import cargar_documento_estruturado
try:
    cargar_documento_estruturado(sys.argv[1])
    print("CARGOU")
except Exception as e:
    print(type(e).__name__)
"""

# O traballo da xanela (`/traballo`), tal cal, e o que a pantalla ensinaría.
# O do Reductor (conversor), sen anonimizar.
_CONVERTER = """
import json, sys
from anonimizador import conversor
r = conversor.converter(sys.argv[1], saida=sys.argv[2])
print(json.dumps({"documentos": sorted(r.documentos), "erros": r.erros}))
"""


def _noutro_proceso(codigo: str, *args, idioma: str = "es") -> subprocess.CompletedProcess:
    contorno = dict(os.environ, ANONIMIZADOR_IDIOMA=idioma, PYTHONIOENCODING="utf-8")
    contorno["PYTHONPATH"] = os.pathsep.join(filter(None, [_SRC, contorno.get("PYTHONPATH")]))
    return subprocess.run([sys.executable, "-c", codigo, *map(str, args)], env=contorno, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=600)


class _Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()


class TestCargarPdfFalso(_Base):
    def test_rexeitase_coma_ficheiro_danado_sen_pechar_o_programa(self):
        for i, (caso, datos) in enumerate(_non_pdf().items()):
            with self.subTest(caso):
                ruta = self.dir / f"{i}.pdf"
                ruta.write_bytes(datos)
                proceso = _noutro_proceso(_CARGAR, ruta)
                self.assertEqual(proceso.returncode, 0, proceso.stderr[-2000:])
                self.assertIn(proceso.stdout.strip().splitlines()[-1], ("FileDataError", "EmptyFileError"))

    def test_un_pdf_de_verdade_segue_cargando(self):
        ruta = self.dir / "bo.PDF"
        ruta.write_bytes(_pdf_bo())
        proceso = _noutro_proceso(_CARGAR, ruta)
        self.assertEqual(proceso.stdout.strip().splitlines()[-1], "CARGOU", proceso.stderr[-2000:])


class TestConversorConPdfFalso(_Base):
    def test_cartafol_o_resto_do_lote_segue_e_o_aviso_vai_no_idioma(self):
        entrada = self.dir / "entrada"
        entrada.mkdir()
        (entrada / "a_falso.pdf").write_bytes(_imaxe("PNG"))
        (entrada / "b.pdf").write_bytes(_pdf_bo())
        for idioma, aviso in AVISOS.items():
            with self.subTest(idioma):
                proceso = _noutro_proceso(_CONVERTER, entrada, self.dir / f"saida_{idioma}", idioma=idioma)
                self.assertEqual(proceso.returncode, 0, proceso.stderr[-2000:])
                resultado = json.loads(proceso.stdout.strip().splitlines()[-1])
                self.assertEqual(resultado["documentos"], ["b.pdf"])
                self.assertEqual(resultado["erros"], {"a_falso.pdf": f"FileDataError: {aviso}"})


if __name__ == "__main__":
    unittest.main()
