"""Os .zip no motor (`pipeline.preparar_zip` / `gardar_zip_preparado` /
`anonimizar_zip`): nada sae sen anonimizar por ningún camiño -- zip danado,
con contrasinal, demasiado grande, zip dentro de zip, rutas con `..` ou erro ao
escribir. Casos de motor traídos das probas da interface do anonimizador (alí
pasaban pola web). Datos inventados."""
import os

# Estas probas escribíronse cos códigos en galego (PERSOA_...).
os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")
import io
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path
from unittest import mock

import docx
import fitz

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from anonimizador import pipeline
from anonimizador.pipeline import (
    LimiteDescompresion,
    ZipRexeitado,
    gardar_zip_preparado,
    listar_ficheiros_soportados,
    preparar_zip,
)
from anonimizador.registry import RexistroCorrespondencias

# Todo o que nunca pode quedar á vista (nomes, DNI, teléfono, correo).
REAIS = ["Xosé", "Carballo", "Portela", "12345678", "600123456", "xose.carballo",
         "Ferrándiz", "Salcedo", "30014811"]
TEXTO_XOSE = ("Comparece Xosé Carballo Portela, con DNI 12345678Z, teléfono 600123456 "
              "e correo xose.carballo@example.com, e presenta a demanda.")
TEXTO_MANUEL = "Manuel Ferrándiz Salcedo, con DNI 30014811-Z, declarou como testemuña."
# Dá un aviso de posible fuga sen detectar (ver test_automatico_revisar).
TEXTO_FUGA = "Comparece don Xoán Páez Veiga. Referencia 34867809 do expediente."


def _docx_bytes(texto: str, autor: str) -> bytes:
    doc = docx.Document()
    doc.add_paragraph().add_run(texto).bold = True
    doc.core_properties.author = autor
    doc.core_properties.title = "Informe de " + autor
    saida = io.BytesIO()
    doc.save(saida)
    return saida.getvalue()


def _pdf_bytes(texto: str, autor: str) -> bytes:
    doc = fitz.open()
    doc.new_page().insert_text((72, 72), texto, fontsize=10)
    doc.set_metadata({"author": autor, "title": "Escrito de " + autor})
    return doc.tobytes()


def _zip(ruta: Path, entradas: dict) -> Path:
    with zipfile.ZipFile(ruta, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, datos in entradas.items():
            z.writestr(nome, datos)
    return ruta


def _textos_do_zip(ruta: Path) -> dict:
    """Todo o texto de cada entrada, metadatos incluídos (o XML enteiro dun
    .docx/.odt, o texto e os metadatos dun PDF)."""
    textos = {}
    with zipfile.ZipFile(ruta) as z:
        for nome in z.namelist():
            datos = z.read(nome)
            if nome.endswith((".docx", ".odt")):
                with zipfile.ZipFile(io.BytesIO(datos)) as d:
                    textos[nome] = "\n".join(d.read(m).decode("utf-8", "replace") for m in d.namelist())
            elif nome.endswith(".pdf"):
                pdf = fitz.open(stream=datos, filetype="pdf")
                textos[nome] = "".join(p.get_text() for p in pdf) + str(pdf.metadata) + (pdf.get_xml_metadata() or "")
            else:
                textos[nome] = datos.decode("utf-8")
    return textos


class _Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.rexistro = RexistroCorrespondencias(str(self.dir / "rexistro"))
        self.saida = self.dir / "saida.anonimizado.zip"

    def tearDown(self):
        self._tmp.cleanup()

    def anonimizar(self, entrada: Path, **extra) -> dict:
        return pipeline.anonimizar_zip(str(entrada), str(self.saida), self.rexistro, **extra)

    def assertSenDatosReais(self, texto: str, onde: str):
        for real in REAIS:
            self.assertNotIn(real.casefold(), texto.casefold(), f"«{real}» á vista en {onde}")


class TestZipDoMotor(_Base):
    def test_nada_sen_anonimizar_no_zip_de_saida_nin_nos_md(self):
        entrada = _zip(self.dir / "expediente.zip", {
            "Cliente Xosé Carballo Portela/nota.txt": TEXTO_XOSE,
            "Cliente Xosé Carballo Portela/Informe Manuel Ferrándiz Salcedo.docx":
                _docx_bytes(TEXTO_MANUEL, "Xosé Carballo Portela"),
            "escritos/Escrito Manuel Ferrándiz Salcedo.pdf": _pdf_bytes(TEXTO_MANUEL, "Manuel Ferrándiz Salcedo"),
            "planos/plano Carballo.dwg": b"\x00\x01binario",
            "__MACOSX/Cliente Xosé Carballo Portela/._nota.txt": b"\x00\x05",
            "Cliente Xosé Carballo Portela/._nota.txt": b"\x00\x05",
        })
        resultado = self.anonimizar(entrada, copia_md=True)
        textos = _textos_do_zip(self.saida)
        for nome, texto in textos.items():
            self.assertSenDatosReais(nome, "o nome dunha entrada")
            self.assertSenDatosReais(texto, nome)
        nomes = sorted(textos)
        # Mesma estrutura: 3 documentos (txt, docx, pdf), cada un coa súa copia .md.
        self.assertEqual(len([n for n in nomes if n.endswith(".md")]), 3, nomes)
        self.assertEqual(len([n for n in nomes if not n.endswith(".md")]), 3, nomes)
        self.assertTrue(any(n.startswith("escritos/") and n.endswith(".anonimizado.pdf") for n in nomes), nomes)
        self.assertTrue(any(n.endswith(".anonimizado.docx") for n in nomes), nomes)
        # Nada do que non se pode analizar entra no zip, e dise o motivo.
        self.assertFalse(any("dwg" in n or "MACOSX" in n or "/._" in n for n in nomes), nomes)
        self.assertEqual(resultado["motivos"]["planos/plano Carballo.dwg"], "formato")
        self.assertEqual(sorted(m for _, m in resultado["omisions"]),
                         ["formato", "metadatos_macos", "metadatos_macos"])

    def test_mesmo_codigo_nun_documento_solto_e_dentro_do_zip(self):
        solto = self.dir / "demanda.txt"
        solto.write_text(TEXTO_XOSE, encoding="utf-8")
        texto_solto, _ = pipeline.anonimizar_e_gardar(
            str(solto), str(self.dir / "demanda.anonimizado.txt"), self.rexistro)
        codigo = re.search(r"PERSOA_\d+", texto_solto).group(0)
        self.anonimizar(_zip(self.dir / "exp.zip", {
            "Xosé Carballo Portela/indice.txt": "Índice do expediente, sen nomes.",
            "Xosé Carballo Portela/escrito.txt": TEXTO_XOSE,
        }))
        textos = _textos_do_zip(self.saida)
        escrito = next(t for n, t in textos.items() if n.endswith("escrito.anonimizado.txt"))
        self.assertIn(codigo, escrito)
        # O cartafol interno leva ese mesmo código, tamén para o índice (que
        # non nomea a ninguén): as persoas de todo o zip valen para os nomes.
        for nome in textos:
            self.assertEqual(nome.split("/")[0], codigo, sorted(textos))

    def test_entradas_duplicadas_conservan_cada_informe(self):
        entrada = self.dir / "dup.zip"
        with zipfile.ZipFile(entrada, "w") as z, warnings.catch_warnings():
            warnings.simplefilter("ignore")  # zipfile avisa do nome duplicado
            z.writestr("nota.txt", TEXTO_FUGA)
            z.writestr("nota.txt", "Documento sen nomes.")
        resultado = self.anonimizar(entrada)
        self.assertEqual([d["nome"] for d in resultado["documentos"]], ["nota.txt", "nota.txt"])
        self.assertEqual(len(resultado["ficheiros"]), 2)
        self.assertEqual(len(set(resultado["saidas"].values())), 2)
        self.assertEqual(len(_textos_do_zip(self.saida)), 2)

    def test_zip_danado_ou_con_contrasinal_rexeitase_sen_escribir_nada(self):
        roto = self.dir / "roto.zip"
        roto.write_bytes(b"isto non e un zip")
        # Zip válido por fóra pero cos datos estragados (CRC mal ao descomprimir).
        bo = _zip(self.dir / "bo.zip", {"Xosé Carballo Portela.txt": TEXTO_XOSE * 20})
        datos = bytearray(bo.read_bytes())
        datos[60:90] = b"\xff" * 30
        estragado = self.dir / "estragado.zip"
        estragado.write_bytes(bytes(datos))
        # Contrasinal: o bit de cifrado na entrada (zipfile non sabe cifrar).
        cifrado = bytearray(_zip(self.dir / "s.zip", {"Xosé Carballo Portela.txt": TEXTO_XOSE}).read_bytes())
        cifrado[6] |= 0x1  # cabeceira local
        cifrado[cifrado.index(b"PK\x01\x02") + 8] |= 0x1  # directorio central
        secreto = self.dir / "secreto.zip"
        secreto.write_bytes(bytes(cifrado))
        for entrada, motivo in ((roto, "zip_ilexible"), (estragado, "zip_ilexible"), (secreto, "zip_cifrado")):
            with self.subTest(entrada=entrada.name):
                with self.assertRaises(ZipRexeitado) as e:
                    self.anonimizar(entrada)
                self.assertEqual(e.exception.motivo, motivo)
                self.assertFalse(self.saida.exists())

    def test_zip_dentro_de_zip_non_se_abre(self):
        interior = io.BytesIO()
        with zipfile.ZipFile(interior, "w") as z:
            z.writestr("Xosé Carballo Portela.txt", TEXTO_XOSE)
        resultado = self.anonimizar(_zip(self.dir / "exterior.zip", {
            "dentro/Expediente Carballo.zip": interior.getvalue(),
            "nota.txt": TEXTO_MANUEL,
        }))
        textos = _textos_do_zip(self.saida)
        self.assertEqual(list(textos), ["nota.anonimizado.txt"])
        self.assertSenDatosReais("".join(textos.values()), "o zip de saída")
        self.assertEqual(resultado["motivos"], {"dentro/Expediente Carballo.zip": "zip_dentro_de_zip"})

    def test_rutas_con_puntos_non_saen_do_cartafol(self):
        self.anonimizar(_zip(self.dir / "malo.zip", {
            "../../fora/Xosé Carballo Portela.txt": TEXTO_XOSE,
            "/absoluta/nota.txt": TEXTO_MANUEL,
            "C:/unidade/outra.txt": TEXTO_MANUEL,
            "..\\..\\barras\\informe.txt": TEXTO_MANUEL,
        }))
        textos = _textos_do_zip(self.saida)
        self.assertEqual(len(textos), 4, sorted(textos))
        for nome in textos:
            partes = nome.split("/")
            self.assertNotIn("..", partes, nome)
            self.assertFalse(nome.startswith("/") or ":" in partes[0] or "\\" in nome, nome)
            self.assertSenDatosReais(nome, "o nome dunha entrada")
        self.assertTrue(any(n.startswith("fora/") for n in textos), sorted(textos))
        self.assertFalse((self.dir / "fora").exists())

    def test_nomes_con_unidade_ou_caracteres_invalidos_en_windows(self):
        """`C:nota.txt` (unidade relativa), `a:b` (fluxo alternativo en NTFS)
        e `<>"|?*` non poden chegar ao zip de saída: en Windows o nome
        cambiaría ao escribir ou ao descomprimir e podería pisar a
        `nota.txt` (saltándose o contador de nomes repetidos). Tampouco un
        cartafol con punto ou espazo final, que Windows lle quita."""
        self.anonimizar(_zip(self.dir / "raro.zip", {
            "C:nota.txt": TEXTO_MANUEL,
            "nota.txt": TEXTO_MANUEL,
            "a:b.txt": TEXTO_MANUEL,
            'x<>"|?*.txt': TEXTO_MANUEL,
            "carpeta. /fin.txt": TEXTO_MANUEL,
            "carpeta/fin.txt": TEXTO_MANUEL,
        }))
        with zipfile.ZipFile(self.saida) as z:
            nomes = z.namelist()
        self.assertEqual(len(nomes), 6, nomes)
        self.assertEqual(len({n.casefold() for n in nomes}), 6, nomes)
        for nome in nomes:
            self.assertFalse(set('<>:"|?*\\') & set(nome), nome)
            for parte in nome.split("/"):
                self.assertFalse(parte.endswith((" ", ".")), nome)

    def test_limite_de_descompresion_compartido_no_lote(self):
        a = _zip(self.dir / "a.zip", {"a.txt": TEXTO_MANUEL})
        b = _zip(self.dir / "b.zip", {"Xosé Carballo Portela.txt": TEXTO_XOSE})
        limite = LimiteDescompresion(len(TEXTO_MANUEL.encode()) + 10)
        preparar_zip(str(a), self.rexistro, limite=limite).limpar()
        with self.assertRaises(ZipRexeitado) as e:
            preparar_zip(str(b), self.rexistro, limite=limite)
        self.assertEqual(e.exception.motivo, "zip_demasiado_grande")

    def test_un_zip_xa_anonimizado_non_se_volve_procesar(self):
        _zip(self.dir / "exp.zip", {"nota.txt": TEXTO_MANUEL})
        _zip(self.dir / "exp.anonimizado.zip", {"nota.anonimizado.txt": "x"})
        soportados, omitidos = listar_ficheiros_soportados(str(self.dir))
        self.assertEqual([Path(s).name for s in soportados], ["exp.zip"])
        self.assertIn("exp.anonimizado.zip", [Path(o).name for o in omitidos])


class TestFasesDoZip(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.rexistro = RexistroCorrespondencias(str(self.dir / "rexistro"))

    def tearDown(self):
        self._tmp.cleanup()

    def test_erro_ao_escribir_non_deixa_zip_a_medias(self):
        entrada = _zip(self.dir / "e.zip", {"a.txt": TEXTO_XOSE, "b.txt": TEXTO_MANUEL})
        saida = self.dir / "e.anonimizado.zip"
        preparado = preparar_zip(str(entrada), self.rexistro)
        try:
            with mock.patch.object(pipeline, "_anonimizar_cartafoles_ruta", side_effect=RuntimeError("proba")):
                with self.assertRaises(RuntimeError):
                    gardar_zip_preparado(preparado, str(saida), self.rexistro)
        finally:
            preparado.limpar()
        self.assertFalse(saida.exists())
        self.assertFalse(preparado.dir.exists())
        self.assertEqual(list(self.dir.glob(".anonimizando-*")), [])

    def test_cabeceira_mentirosa_rexeitase(self):
        """O directorio central di 10 bytes e hai 5000: non se descomprime
        máis do declarado nin do límite, e o zip rexéitase enteiro."""
        datos = bytearray(_zip(self.dir / "orixe.zip", {"a.txt": "x" * 5000}).read_bytes())
        central = datos.index(b"PK\x01\x02")
        datos[central + 24:central + 28] = (10).to_bytes(4, "little")
        entrada = self.dir / "e.zip"
        entrada.write_bytes(bytes(datos))
        with self.assertRaises(ZipRexeitado) as e:
            preparar_zip(str(entrada), self.rexistro, limite=LimiteDescompresion(1000))
        # CPython non entrega máis do declarado: remata en CRC mal.
        self.assertEqual(e.exception.motivo, "zip_ilexible")

    def test_conta_real_ao_descomprimir_corta_se_pasa_do_limite(self):
        """Defensa por se a libraría entregase máis bytes ca os declarados
        (CPython non o fai: simúlase)."""
        entrada = _zip(self.dir / "e.zip", {"a.txt": "x" * 10})
        with mock.patch.object(zipfile.ZipFile, "open", lambda *a, **k: io.BytesIO(b"x" * 5000)):
            with self.assertRaises(ZipRexeitado) as e:
                preparar_zip(str(entrada), self.rexistro, limite=LimiteDescompresion(1000))
        self.assertEqual(e.exception.motivo, "zip_demasiado_grande")

    def test_cabeceira_maior_co_limite_rexeitase_sen_descomprimir(self):
        entrada = _zip(self.dir / "e.zip", {"a.txt": "x" * 5000})
        limite = LimiteDescompresion(1000)
        with self.assertRaises(ZipRexeitado) as e:
            preparar_zip(str(entrada), self.rexistro, limite=limite)
        self.assertEqual(e.exception.motivo, "zip_demasiado_grande")
        self.assertEqual(limite.queda, 1000)

    def test_no_temporal_hai_como_moito_un_orixinal_a_vez(self):
        """Se o programa morre a medias, no temporal do sistema non pode
        quedar o zip enteiro descomprimido: cada orixinal extráese xusto
        antes de procesalo e bórrase despois."""
        entrada = _zip(self.dir / "e.zip", {f"d{i}.txt": TEXTO_XOSE for i in range(4)})
        orixinal = pipeline.cargar_documento_estruturado
        vistos = []

        def cargar(ruta):
            vistos.append(len(list(Path(ruta).parent.parent.glob("*/documento.*"))))
            return orixinal(ruta)

        with mock.patch.object(pipeline, "cargar_documento_estruturado", cargar):
            preparado = preparar_zip(str(entrada), self.rexistro)
        try:
            self.assertEqual(vistos, [1, 1, 1, 1])
            self.assertEqual(list(preparado.dir.glob("*/documento.*")), [])
        finally:
            preparado.limpar()

    def test_limpa_os_temporais_orfos_propios_dun_proceso_morto(self):
        proceso = subprocess.run([sys.executable, "-c", "import os; print(os.getpid())"],
                                 capture_output=True, text=True, check=True)
        morto = int(proceso.stdout)
        raiz = self.dir / "tmp"
        raiz.mkdir()
        orfo = raiz / f"anonimizador-zip-{morto}-abc"
        (orfo / "0").mkdir(parents=True)
        (orfo / "0" / "documento.txt").write_text(TEXTO_XOSE, encoding="utf-8")
        vivo = raiz / f"anonimizador-zip-{os.getppid()}-def"  # outra instancia aínda aberta
        vivo.mkdir()
        alleo = raiz / "outro-programa-xyz"
        alleo.mkdir()
        saida = self.dir / "saida"
        saida.mkdir()
        (saida / f".anonimizando-{morto}-q.zip.tmp").write_bytes(b"PK")
        (saida / f".anonimizando-{os.getppid()}-r.zip.tmp").write_bytes(b"PK")
        entrada = _zip(self.dir / "e.zip", {"a.txt": TEXTO_MANUEL})
        with mock.patch.object(tempfile, "tempdir", str(raiz)):
            preparado = preparar_zip(str(entrada), self.rexistro)
            try:
                self.assertTrue(preparado.dir.name.startswith(f"anonimizador-zip-{os.getpid()}-"))
                gardar_zip_preparado(preparado, str(saida / "e.anonimizado.zip"), self.rexistro)
            finally:
                preparado.limpar()
        self.assertFalse(orfo.exists())
        self.assertTrue(vivo.exists())
        self.assertTrue(alleo.exists())
        self.assertEqual(sorted(p.name for p in saida.iterdir()),
                         sorted([f".anonimizando-{os.getppid()}-r.zip.tmp", "e.anonimizado.zip"]))

    def test_documento_roto_dentro_queda_fora_e_os_demais_saen(self):
        entrada = _zip(self.dir / "e.zip", {"roto.pdf": b"%PDF-1.4 roto", "nota.txt": TEXTO_MANUEL})
        resultado = pipeline.anonimizar_zip(str(entrada), str(self.dir / "s.zip"), self.rexistro)
        self.assertEqual(resultado["motivos"], {"roto.pdf": "documento_ilexible"})
        with zipfile.ZipFile(self.dir / "s.zip") as z:
            self.assertEqual(z.namelist(), ["nota.anonimizado.txt"])

    def test_nomes_iguais_despois_de_anonimizar_non_se_pisan(self):
        entrada = _zip(self.dir / "e.zip", {
            "Xosé Carballo Portela.txt": TEXTO_XOSE, "xosé carballo portela.TXT": TEXTO_XOSE,
        })
        resultado = pipeline.anonimizar_zip(str(entrada), str(self.dir / "s.zip"), self.rexistro)
        saidas = list(resultado["saidas"].values())
        self.assertEqual(len({s.casefold() for s in saidas}), 2, saidas)

    def test_persoa_que_aparece_no_segundo_documento_do_zip(self):
        """k>1 dentro do zip: o cartafol interno nomea a unha persoa que só
        aparece no SEGUNDO documento. Se os nomes se fixasen tras o primeiro
        documento, o escrito levaría un código novo marcado coma posible
        homónimo; debe saír igual ca o mesmo escrito solto."""
        entrada = _zip(self.dir / "Expediente Xosé Carballo Portela.zip", {
            "Xosé Carballo Portela/1 indice.txt": "Índice do expediente, sen nomes.",
            "Xosé Carballo Portela/2 escrito.txt": TEXTO_XOSE,
        })
        resultado = pipeline.anonimizar_zip(str(entrada), str(self.dir / "s.zip"), self.rexistro)
        informe = resultado["ficheiros"]["Xosé Carballo Portela/2 escrito.txt"]
        self.assertEqual([p["marcado_para_revision"] for p in informe["persoas"]], [False])
        with zipfile.ZipFile(self.dir / "s.zip") as z:
            textos = {n: z.read(n).decode("utf-8") for n in z.namelist()}
        escrito = next(t for n, t in textos.items() if n.endswith("2 escrito.anonimizado.txt"))
        solto_rexistro = RexistroCorrespondencias(str(self.dir / "rex_solto"))
        solto = self.dir / "escrito.txt"
        solto.write_text(TEXTO_XOSE, encoding="utf-8")
        texto_solto, informe_solto = pipeline.anonimizar_e_gardar(
            str(solto), str(self.dir / "escrito.anonimizado.txt"), solto_rexistro)
        self.assertEqual(escrito, texto_solto)
        self.assertEqual([p["marcado_para_revision"] for p in informe_solto["persoas"]], [False])
        codigo = re.search(r"PERSOA_\d+", escrito).group(0)
        self.assertEqual({n.split("/")[0] for n in textos}, {codigo})

    def test_fallo_ao_escribir_non_pisa_un_zip_completo_anterior(self):
        entrada = _zip(self.dir / "e.zip", {"a.txt": TEXTO_XOSE})
        saida = self.dir / "e.anonimizado.zip"
        saida.write_bytes(b"ZIP COMPLETO ANTERIOR")
        preparado = preparar_zip(str(entrada), self.rexistro)
        try:
            with mock.patch.object(pipeline, "_anonimizar_cartafoles_ruta", side_effect=RuntimeError("proba")):
                with self.assertRaises(RuntimeError):
                    gardar_zip_preparado(preparado, str(saida), self.rexistro)
        finally:
            preparado.limpar()
        self.assertEqual(saida.read_bytes(), b"ZIP COMPLETO ANTERIOR")
        self.assertEqual(sorted(p.name for p in self.dir.iterdir() if p.is_file()), ["e.anonimizado.zip", "e.zip"])

    def test_permissionerror_ao_substituir_non_deixa_temporal_nin_pisa_o_anterior(self):
        """Windows: o zip anterior está aberto noutro programa e o
        renomeamento falla con PermissionError (tamén despois dos reintentos)."""
        entrada = _zip(self.dir / "e.zip", {"a.txt": TEXTO_XOSE})
        saida = self.dir / "e.anonimizado.zip"
        saida.write_bytes(b"ZIP COMPLETO ANTERIOR")
        preparado = preparar_zip(str(entrada), self.rexistro)
        try:
            with mock.patch.object(pipeline, "substituir_con_reintentos",
                                   side_effect=PermissionError(13, "aberto noutro programa")):
                with self.assertRaises(PermissionError):
                    gardar_zip_preparado(preparado, str(saida), self.rexistro)
        finally:
            preparado.limpar()
        self.assertEqual(saida.read_bytes(), b"ZIP COMPLETO ANTERIOR")
        self.assertEqual(list(self.dir.glob(".anonimizando-*")), [])

    def test_borrar_o_temporal_reintenta_tras_permissionerror(self):
        entrada = _zip(self.dir / "e.zip", {"a.txt": TEXTO_XOSE})
        preparado = preparar_zip(str(entrada), self.rexistro)
        orixinal = Path.unlink
        fallos = []

        def unlink_que_falla_unha_vez(ruta, *a, **k):
            if ruta.name.startswith(".anonimizando-") and not fallos:
                fallos.append(ruta)
                raise PermissionError(32, "usado por outro proceso")
            return orixinal(ruta, *a, **k)

        try:
            with mock.patch.object(pipeline, "substituir_con_reintentos", side_effect=PermissionError(32, "x")), \
                    mock.patch.object(Path, "unlink", unlink_que_falla_unha_vez), \
                    mock.patch.object(pipeline.time, "sleep"):
                with self.assertRaises(PermissionError):
                    gardar_zip_preparado(preparado, str(self.dir / "s.zip"), self.rexistro)
        finally:
            preparado.limpar()
        self.assertEqual(len(fallos), 1)
        self.assertEqual(list(self.dir.glob(".anonimizando-*")), [])
        self.assertFalse((self.dir / "s.zip").exists())


class TestTemporaisEnWindows(_Base):
    """Caso real (portátil Windows, 15/11/2026): un zip cun PDF dentro
    fallaba enteiro con `PermissionError: [WinError 32] ... documento.pdf`
    ao borrar o orixinal extraído (PyMuPDF aínda o tiña aberto). Un fallo ao
    BORRAR un temporal nunca pode converter en erro un zip ben anonimizado."""

    def _zip_con_pdf(self):
        return _zip(self.dir / "demanda presentada.zip", {
            "Justificante presentacion demanda.pdf": _pdf_bytes(TEXTO_MANUEL, "Manuel Ferrándiz Salcedo"),
            "nota.txt": TEXTO_XOSE,
        })

    def test_permissionerror_ao_borrar_o_orixinal_extraido_non_fai_fallar_o_zip(self):
        entrada = self._zip_con_pdf()
        orixinal = Path.unlink

        def unlink_bloqueado(ruta, *a, **k):
            if ruta.name.startswith("documento."):
                raise PermissionError(32, "O proceso non ten acceso ao ficheiro porque está sendo utilizado por outro proceso")
            return orixinal(ruta, *a, **k)

        with mock.patch.object(Path, "unlink", unlink_bloqueado), mock.patch("time.sleep"):
            resultado = self.anonimizar(entrada)
        self.assertEqual(resultado["omitidos"], [])
        textos = _textos_do_zip(self.saida)
        self.assertTrue(any(n.endswith(".anonimizado.pdf") for n in textos), sorted(textos))
        self.assertSenDatosReais("".join(textos.values()) + "".join(textos), "o zip")

    def test_se_o_temporal_non_se_pode_borrar_dio_e_o_zip_vale(self):
        entrada = self._zip_con_pdf()
        rmtree_real = shutil.rmtree
        quedan = []

        def rmtree_bloqueado(ruta, ignore_errors=False, **k):
            if Path(ruta).name.startswith("anonimizador-zip-"):
                quedan.append(Path(ruta))
                if ignore_errors:
                    return
                raise PermissionError(32, "usado por outro proceso")
            return rmtree_real(ruta, ignore_errors=ignore_errors, **k)

        try:
            with mock.patch("anonimizador.temporales.shutil.rmtree", rmtree_bloqueado), mock.patch("time.sleep"):
                preparado = preparar_zip(str(entrada), self.rexistro)
                gardar_zip_preparado(preparado, str(self.saida), self.rexistro)
                self.assertFalse(preparado.limpar())
            self.assertTrue(self.saida.exists())
            self.assertTrue(quedan)
            self.assertTrue(quedan[0].exists())
            # O seguinte zip, no MESMO proceso, bórrao.
            seguinte = _zip(self.dir / "seguinte.zip", {"a.txt": TEXTO_MANUEL})
            preparar_zip(str(seguinte), self.rexistro).limpar()
            self.assertFalse(quedan[0].exists())
        finally:
            for ruta in quedan:
                rmtree_real(ruta, ignore_errors=True)

    def test_o_pdf_queda_pechado_ao_rematar_cada_documento(self):
        entrada = self._zip_con_pdf()
        orixinal = pipeline.cargar_documento_estruturado
        documentos = []

        def cargar(ruta):
            texto, contexto = orixinal(ruta)
            if contexto and contexto.get("tipo") == "pdf":
                documentos.append(contexto["documento"])
            return texto, contexto

        with mock.patch.object(pipeline, "cargar_documento_estruturado", cargar):
            preparado = preparar_zip(str(entrada), self.rexistro)
        try:
            self.assertEqual(len(documentos), 1)
            self.assertTrue(documentos[0].is_closed)
        finally:
            preparado.limpar()


if __name__ == "__main__":
    unittest.main()
