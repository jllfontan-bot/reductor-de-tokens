"""Que pasa cando o lector de imaxes (Tesseract) cae.

Úsase un `tesseract` falso, posto diante no PATH, que morre (cun sinal; en
Windows, co código dunha caída real) as veces que se lle pide e, despois,
chama ao de verdade. O importante: un
ficheiro cunha imaxe sen ler NUNCA sae coma se estivese ben."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import contextlib
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import fitz
import pytesseract
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from anonimizador import cli_conversor, conversor, diagnostico, idioma, lector_imaxes, pantalla_conversor, pdf, pipeline
from anonimizador.lector_imaxes import OcrFallido, Vixia
from anonimizador.registry import RexistroCorrespondencias

_TESSERACT = shutil.which("tesseract")
_NOME = "Manuel Ferrándiz Salcedo"
_SEMPRE = 10_000

# Cae mentres `quedan` sexa maior ca 0; `caer_en` limita as chamadas que caen.
_FALSO = """#!/bin/sh
case "$*" in
  *--version*) exec "{real}" "$@" ;;
  *--list-langs*) [ -e "{dir}/caer_en_idiomas" ] || exec "{real}" "$@" ;;
esac
n=$(cat "{dir}/quedan")
if [ "$n" -gt 0 ]; then
  echo $((n - 1)) > "{dir}/quedan"
  echo x >> "{dir}/caidas"
  kill -SEGV $$
fi
exec "{real}" "$@"
"""

# O mesmo para Windows, onde non hai `sh` nin sinais: sae con 0xC00000FD, unha das caídas vistas alí.
_FALSO_WINDOWS = """@echo off
if "%~1"=="--version" goto real
if "%~1"=="--list-langs" if not exist "%~dp0caer_en_idiomas" goto real
set /p n=<"%~dp0quedan"
if %n% GTR 0 goto caer
:real
"{real}" %*
exit %errorlevel%
:caer
set /a n-=1
>"%~dp0quedan" echo %n%
>>"%~dp0caidas" echo x
exit -1073741571
"""
_WINDOWS = os.name == "nt"
_CAIDA = "OCR-C00000FD" if _WINDOWS else "OCR-SIG11"


def _imaxe(texto: str = f"Comparece {_NOME}, con DNI 30014811-Z") -> bytes:
    imaxe = Image.new("RGB", (1500, 220), "white")
    letra = ImageFont.load_default(size=44)
    ImageDraw.Draw(imaxe).text((40, 80), texto, fill="black", font=letra)
    datos = io.BytesIO()
    imaxe.save(datos, "PNG")
    return datos.getvalue()


@unittest.skipIf(_TESSERACT is None, "precisa Tesseract")
class _ConLectorFalso(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.falso = self.dir / "falso"
        self.falso.mkdir()
        guion = self.falso / ("tesseract.cmd" if _WINDOWS else "tesseract")
        if _WINDOWS:
            guion.write_text(_FALSO_WINDOWS.format(real=_TESSERACT), encoding="oem")
        else:
            guion.write_text(_FALSO.format(real=_TESSERACT, dir=self.falso))
            guion.chmod(0o755)
        self.caer(0)
        self.entrada = self.dir / "entrada"
        self.entrada.mkdir()
        self.saida = self.dir / "saida"
        self.rexistro_dir = str(self.dir / "rexistro")
        for parche in (
            mock.patch.dict(os.environ, {"PATH": f"{self.falso}{os.pathsep}{os.environ['PATH']}"}),
            # Windows só busca .exe no PATH: ao .cmd hai que chamalo pola súa ruta.
            mock.patch.object(pytesseract.pytesseract, "tesseract_cmd", str(guion) if _WINDOWS else "tesseract"),
            mock.patch.object(lector_imaxes, "_PAUSA", 0),
        ):
            parche.start()
            self.addCleanup(parche.stop)
        pdf._idiomas_instalados.cache_clear()
        self.addCleanup(pdf._idiomas_instalados.cache_clear)
        self.log = io.StringIO()
        redirixido = contextlib.redirect_stderr(self.log)
        redirixido.__enter__()
        self.addCleanup(redirixido.__exit__, None, None, None)

    def caer(self, veces: int) -> None:
        (self.falso / "quedan").write_text(str(veces))
        (self.falso / "caidas").write_text("")

    def caidas(self) -> int:
        return len((self.falso / "caidas").read_text().split())

    def rexistro(self):
        return RexistroCorrespondencias(self.rexistro_dir)

    def imaxes(self, *nomes) -> None:
        for nome in nomes:
            (self.entrada / nome).write_bytes(_imaxe())

    def converter(self, entrada=None, **opcions):
        if opcions.get("anonimizar"):
            opcions["rexistro"] = self.rexistro()
        return conversor.converter(str(entrada or self.entrada), saida=str(self.saida), **opcions)

    def saidas(self) -> list:
        return sorted(p.name for p in self.saida.rglob("*") if p.is_file()) if self.saida.exists() else []

    def pantalla(self, rutas: list, **opcions) -> tuple:
        """(evento final, resumo) dunha conversión lanzada desde a pantalla."""
        eventos = []
        api = pantalla_conversor.Api(emitir=lambda e, d: eventos.append((e, d)), rexistro_dir=self.rexistro_dir,
                                     usar_chaveiro=False)
        resposta = api.converter({"rutas": [str(r) for r in rutas], "saida": str(self.saida), "modo": "automatico",
                                  **opcions})
        self.assertEqual(resposta, {"ok": True})
        api._fio.join(120)
        return eventos[-1]


class TestReintento(_ConLectorFalso):
    def test_unha_caida_solta_non_se_nota(self):
        (self.entrada / "a.png").write_bytes(_imaxe())
        texto_ben, _ = pipeline.cargar_documento_estruturado(str(self.entrada / "a.png"))
        self.assertIn("Salcedo", texto_ben)
        self.caer(1)
        texto, _ = pipeline.cargar_documento_estruturado(str(self.entrada / "a.png"))
        self.assertEqual(self.caidas(), 1)
        self.assertEqual(texto, texto_ben)

    def test_duas_caidas_rexeitan_o_ficheiro(self):
        (self.entrada / "a.png").write_bytes(_imaxe())
        self.caer(_SEMPRE)
        with self.assertRaises(OcrFallido) as contexto:
            pipeline.cargar_documento_estruturado(str(self.entrada / "a.png"))
        self.assertEqual(self.caidas(), 2)
        self.assertEqual(contexto.exception.codigo, _CAIDA)
        self.assertIn(_CAIDA, str(contexto.exception))

    def test_se_cae_ao_pedir_os_idiomas_non_segue_en_ingles(self):
        (self.entrada / "a.png").write_bytes(_imaxe())
        (self.falso / "caer_en_idiomas").write_text("")
        self.caer(2)  # só caen a lista de idiomas e o seu reintento
        with self.assertRaises(OcrFallido):
            pipeline.cargar_documento_estruturado(str(self.entrada / "a.png"))

    def test_o_log_leva_codigo_tamano_e_modo_pero_non_rutas(self):
        self.imaxes("Manuel Ferrandiz.png")
        self.caer(_SEMPRE)
        self.converter()
        self.assertRegex(self.log.getvalue(), _CAIDA + r", intento 2 de 2: \d+x\d+; --oem 1 --psm \d+; ")
        self.assertNotIn("Ferrandiz", self.log.getvalue())
        self.assertNotIn(tempfile.gettempdir(), self.log.getvalue())


class TestSenSaidaAMedias(_ConLectorFalso):
    def test_a_imaxe_sen_ler_non_da_md(self):
        self.imaxes("a.png")
        for anonimizar in (False, True):
            with self.subTest(anonimizar=anonimizar):
                self.caer(_SEMPRE)
                resultado = self.converter(anonimizar=anonimizar)
                self.assertEqual(self.saidas(), [])
                self.assertEqual(resultado.saidas, [])
                self.assertEqual(resultado.omitidos, [("a.png", "ocr_fallou")])
                self.assertIn(_CAIDA, resultado.erros["a.png"])
                self.assertEqual(len(resultado.fallos), 1)

    def test_un_pdf_con_texto_e_unha_paxina_escaneada_sen_ler_non_se_garda(self):
        """O caso perigoso: o texto da primeira páxina si se le, así que un .md a medias parecería bo."""
        with fitz.open() as documento:
            documento.new_page().insert_text((72, 72), "Texto nativo da primeira paxina, que si se le ben.")
            paxina = documento.new_page()
            paxina.insert_image(fitz.Rect(40, 40, 555, 116), stream=_imaxe())
            documento.save(str(self.entrada / "mixto.pdf"))
        self.assertEqual(self.converter().omitidos, [])
        self.assertIn("Salcedo", (self.saida / "mixto.pdf.md").read_text(encoding="utf-8"))
        shutil.rmtree(self.saida)
        self.caer(_SEMPRE)
        self.assertEqual(self.converter().omitidos, [("mixto.pdf", "ocr_fallou")])
        self.assertEqual(self.saidas(), [])

    def test_o_que_falla_queda_fora_do_md_unico_e_dise(self):
        self.imaxes("a.png", "b.png")
        self.caer(2)  # só cae na primeira
        self.converter(un_so_md=True)
        texto = (self.saida / "entrada.md").read_text(encoding="utf-8")
        self.assertIn("- a.png (non se puido ler unha imaxe)", texto)
        self.assertNotIn("# a.png", texto)
        self.assertIn("# b.png", texto)

    def test_o_motor_deixa_fora_do_zip_o_que_non_se_le(self):
        with zipfile.ZipFile(self.entrada / "a.zip", "w") as z:
            z.writestr("a.png", _imaxe())
            z.writestr("b.png", _imaxe())
        self.caer(2)
        preparado = pipeline.preparar_zip(str(self.entrada / "a.zip"), self.rexistro())
        self.addCleanup(preparado.limpar)
        self.assertEqual(preparado.omisions, [("a.png", "ocr_fallou")])
        self.assertEqual([n for n, *_ in preparado.entradas], ["b.png"])


class TestParadaDoLote(_ConLectorFalso):
    def _parado(self, entrada=None, **opcions):
        with self.assertRaises(conversor.LectorParado) as contexto:
            self.converter(entrada, **opcions)
        return contexto.exception.resultado_parcial

    def test_para_tras_tres_seguidos_e_conserva_o_feito(self):
        (self.entrada / "0.txt").write_text(f"Comparece {_NOME}.", encoding="utf-8")
        self.imaxes(*(f"{i}.png" for i in range(1, 6)))
        for anonimizar, saida in ((False, "0.txt.md"), (True, "0.anonimizado.txt.md")):
            with self.subTest(anonimizar=anonimizar):
                self.caer(_SEMPRE)
                resultado = self._parado(anonimizar=anonimizar)
                self.assertEqual(self.caidas(), 6)  # dous intentos por documento, só en tres
                self.assertEqual(resultado.omitidos, [
                    *((f"{i}.png", "ocr_fallou") for i in (1, 2, 3)), *((f"{i}.png", "lector_parado") for i in (4, 5))])
                self.assertEqual(self.saidas(), [saida])
                shutil.rmtree(self.saida)

    def test_co_md_unico_o_feito_vai_ao_incompleto(self):
        (self.entrada / "0.txt").write_text("Comparece.", encoding="utf-8")
        self.imaxes(*(f"{i}.png" for i in range(1, 6)))
        self.caer(_SEMPRE)
        self._parado(un_so_md=True)
        self.assertEqual(self.saidas(), ["entrada.incompleto.md"])
        self.assertIn("conversión: incompleta", (self.saida / "entrada.incompleto.md").read_text(encoding="utf-8"))

    def test_anonimizando_non_se_rexistra_ninguen_dos_que_non_se_tocaron(self):
        (self.entrada / "0.txt").write_text("Comparece.", encoding="utf-8")
        self.imaxes("1.png", "2.png", "3.png", "4 Manuel Ferrandiz Salcedo.png")
        self.caer(_SEMPRE)
        rexistro = self.rexistro()
        with self.assertRaises(conversor.LectorParado):
            conversor.converter(str(self.entrada), saida=str(self.saida), anonimizar=True, un_so_md=True,
                                rexistro=rexistro)
        self.assertEqual(rexistro._estado["persoas"], {})

    def test_un_zip_co_lector_caido_non_deixa_nada(self):
        with zipfile.ZipFile(self.dir / "a.zip", "w") as z:
            for i in range(5):
                z.writestr(f"{i}.png", _imaxe())
        for un_so_md in (False, True):
            with self.subTest(un_so_md=un_so_md):
                self.caer(_SEMPRE)
                self._parado(self.dir / "a.zip", un_so_md=un_so_md)
                self.assertEqual(self.caidas(), 6)
                self.assertEqual(self.saidas(), [])

    def test_tres_fallos_sen_nada_detras_non_e_unha_parada(self):
        self.imaxes("1.png", "2.png", "3.png")
        self.caer(_SEMPRE)
        self.assertEqual(len(self.converter().omitidos), 3)


class TestPantalla(_ConLectorFalso):
    def test_varios_ficheiros_soltos_son_un_lote(self):
        nomes = [f"{i} Ferrandiz.png" for i in range(5)]
        self.imaxes(*nomes)
        self.caer(_SEMPRE)
        evento, resumo = self.pantalla([self.entrada / n for n in nomes])
        self.assertEqual((evento, self.caidas()), ("parado", 6))
        self.assertEqual([o["nome"] for o in resumo["omitidos"]], nomes)
        self.assertEqual(resumo["lector_fallou"], 3)
        self.assertEqual(self.saidas(), [])
        informe = resumo["informe_erro"]
        self.assertTrue(informe.startswith(f"Reductor de tokens {conversor.VERSION}\n"))
        self.assertIn(f"3 x {_CAIDA}", informe)
        self.assertNotIn("Ferrandiz", informe)
        self.assertNotIn(str(self.dir), informe)

    def test_un_fallo_solto_non_para_e_avisa(self):
        self.imaxes("a.png", "b.png")
        self.caer(2)
        evento, resumo = self.pantalla([self.entrada], anonimizar=True)
        self.assertEqual((evento, resumo["lector_fallou"], len(resumo["saidas"])), ("rematado", 1, 1))

    def test_sen_informe_nos_erros_alleos_ao_lector(self):
        (self.entrada / "roto.pdf").write_bytes(b"isto non e un PDF")
        evento, resumo = self.pantalla([self.entrada / "roto.pdf"])
        self.assertEqual(evento, "rematado")
        self.assertEqual(len(resumo["omitidos"]), 1)
        self.assertIsNone(resumo["informe_erro"])
        self.assertEqual(resumo["lector_fallou"], 0)

    def test_a_parada_vese_como_erro_e_nos_tres_idiomas(self):
        paxina = pantalla_conversor._PLANTILLA.read_text(encoding="utf-8")
        self.assertIn('if (evento === "parado") s.append(el("p", {class: "aviso", role: "alert"}', paxina)
        for lingua in idioma.IDIOMAS:
            for clave in ("ocr.fallou", "ocr.tempo", "conversor.motivo.ocr_fallou", "conversor.motivo.lector_parado",
                          "conversor.cli.parado", "conversor.cli.informe_erro", "pantalla_conversor.parado",
                          "pantalla_conversor.parado_titulo", "pantalla_conversor.lector_fallou",
                          "pantalla_conversor.informe_titulo", "pantalla_conversor.informe_explicacion",
                          "pantalla_conversor.informe_copiar", "pantalla_conversor.informe_copiado"):
                self.assertNotEqual(idioma.t(clave, lingua), clave, (lingua, clave))


class TestLiñaDeOrdes(_ConLectorFalso):
    def test_parada(self):
        (self.entrada / "0.txt").write_text("Comparece.", encoding="utf-8")
        self.imaxes(*(f"{i}.png" for i in range(1, 6)))
        self.caer(_SEMPRE)
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida), mock.patch.object(cli_conversor.consola, "saida_utf8"):
            self.assertEqual(cli_conversor.main([str(self.entrada), "--saida", str(self.saida)]), 1)
        self.assertIn("0.txt.md", saida.getvalue())
        self.assertIn("Proceso parado", self.log.getvalue())
        self.assertIn(f"3 x {_CAIDA}", self.log.getvalue())


class TestVixia(unittest.TestCase):
    def _ficheiro(self, vixia, erro=None, lecturas=0):
        with contextlib.suppress(OcrFallido, ValueError), vixia.ficheiro():
            for _ in range(lecturas):
                lector_imaxes._ler(lambda: "", "")
            if erro is not None:
                raise erro

    def test_so_volve_a_cero_se_o_lector_leu(self):
        vixia = Vixia()
        self._ficheiro(vixia, OcrFallido("OCR-1"))
        self._ficheiro(vixia, OcrFallido("OCR-1"), lecturas=2)
        self._ficheiro(vixia)  # un .txt: non di nada do lector
        self._ficheiro(vixia, ValueError())
        self.assertEqual(vixia.seguidas, 2)
        self._ficheiro(vixia, lecturas=1)
        self.assertEqual(vixia.seguidas, 0)

    def test_tardar_de_mais_non_se_repite_nin_conta_coma_caida(self):
        chamadas = []

        def lento():
            chamadas.append(1)
            raise RuntimeError("Tesseract process timeout")

        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(OcrFallido) as contexto:
            lector_imaxes._ler(lento, "10x10")
        self.assertEqual(len(chamadas), 1)
        vixia = Vixia()
        self._ficheiro(vixia, contexto.exception)
        self.assertEqual(vixia.seguidas, 0)


class TestInforme(unittest.TestCase):
    def test_codigos_de_windows(self):
        with mock.patch.object(lector_imaxes.sys, "platform", "win32"):
            self.assertEqual(lector_imaxes._codigo_de_saida(0xC00000FD), "OCR-C00000FD")
            self.assertEqual(lector_imaxes._codigo_de_saida(-1073740791), "OCR-C0000409")
            self.assertEqual(lector_imaxes._codigo_de_saida(1), "OCR-1")

    def test_bloqueo_de_smart_app_control(self):
        erro = OSError(22, "bloqueado")
        erro.winerror = 4551
        self.assertEqual(lector_imaxes._codigo_do_erro(erro), "OCR-SO4551")

    def test_non_leva_a_mensaxe_nin_a_ruta(self):
        try:
            open(f"/non/existe/{_NOME}.pdf")
        except OSError as e:
            texto = diagnostico.informe("Reductor", [diagnostico.fallo(e)] * 2)
        self.assertIn("2 x FileNotFoundError [test_lector_caido.py:", texto)
        self.assertNotIn("Salcedo", texto)
        self.assertNotIn("/", texto.splitlines()[-1])

    def test_sen_fallos_non_hai_informe(self):
        self.assertIsNone(diagnostico.informe("Reductor", []))


class TestRexistroDePeches(unittest.TestCase):
    def _executar(self, corpo: str) -> tuple:
        codigo = ("import sys, faulthandler; sys.stderr = None; from pathlib import Path\n"
                  "from anonimizador.arranque_conversor import rexistro_de_peches\n"
                  "with rexistro_de_peches(Path(sys.argv[1])):\n    " + corpo)
        entorno = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")}
        with tempfile.TemporaryDirectory() as d:
            resultado = subprocess.run([sys.executable, "-c", codigo, d], env=entorno, capture_output=True)
            return resultado.returncode, (Path(d) / "reductor-peches.log").read_text(encoding="utf-8")

    def test_un_fallo_de_segmento_deixa_rastro(self):
        estado, texto = self._executar("faulthandler._sigsegv()")
        self.assertNotEqual(estado, 0)
        self.assertIn("--- arranque", texto)
        self.assertIn("most recent call first", texto)
        self.assertNotIn("saída normal", texto)

    def test_saida_normal(self):
        estado, texto = self._executar("pass")
        self.assertEqual(estado, 0)
        self.assertIn("--- saída normal ---", texto)

    def test_un_erro_de_python_queda_sen_a_mensaxe(self):
        _, texto = self._executar("raise ValueError('Salcedo')")
        self.assertIn("--- erro: ValueError", texto)
        self.assertNotIn("Salcedo", texto)
        self.assertNotIn("saída normal", texto)

    def test_con_consola_non_escribe_nada(self):
        from anonimizador.arranque_conversor import rexistro_de_peches

        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stderr(io.StringIO()):
            with rexistro_de_peches(Path(d)):
                pass
            self.assertEqual(list(Path(d).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
