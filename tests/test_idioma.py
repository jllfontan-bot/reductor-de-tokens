"""Idioma do programa (inglés por defecto, segundo o sistema; castelán e galego): códigos de
persoa e etiquetas que se escriben nos documentos, preferencia gardada e
reversión aceptando os dous prefixos. Datos inventados."""
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from anonimizador import idioma  # noqa: E402
from anonimizador.pipeline import anonimizar_texto  # noqa: E402
from anonimizador.registry import RexistroCorrespondencias  # noqa: E402

_CONTRASINAL = "contrasinal_proba_1234"
_TEXTO = "Manuel Ferrándiz Salcedo, con DNI 30014811H, vive na rúa do Franco 12 de Santiago."


def _en(lingua):
    return mock.patch.dict(os.environ, {idioma.VARIABLE: lingua})


class TestPreferencia(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._cwd = os.getcwd()
        os.chdir(self._tmp.name)
        self._env = mock.patch.dict(os.environ)
        self._env.start()
        os.environ.pop(idioma.VARIABLE, None)

    def tearDown(self):
        self._env.stop()
        os.chdir(self._cwd)
        self._tmp.cleanup()

    def test_sen_preferencia_e_idioma_descoñecido_e_ingles(self):
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="en"):
            self.assertEqual(idioma.actual(), "en")
        self.assertEqual(idioma.POR_DEFECTO, "en")

    def test_sistema_en_castelan_ou_galego(self):
        for sistema in ("es", "gl"):
            with self.subTest(sistema=sistema), mock.patch.object(idioma, "idioma_do_sistema", return_value=sistema):
                self.assertEqual(idioma.actual(), sistema)

    def test_usuario_antigo_conserva_o_castelan_aínda_que_o_sistema_estea_en_ingles(self):
        (Path(self._tmp.name) / "datos_rexistro").mkdir()
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="en"):
            self.assertEqual(idioma.actual(), "es")
        # quedou gardado: xa non depende do sistema
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="gl"):
            self.assertEqual(idioma.actual(), "es")
        self.assertEqual(idioma.ler_preferencia("idioma"), "es")

    def test_usuario_antigo_con_outras_preferencias_pero_sen_idioma(self):
        (Path(self._tmp.name) / "datos_rexistro").mkdir()
        idioma.gardar_preferencia("copia_md", True)
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="en"):
            self.assertEqual(idioma.actual(), "es")

    def test_usuario_antigo_con_galego_gardado_segue_en_galego(self):
        (Path(self._tmp.name) / "datos_rexistro").mkdir()
        idioma.gardar("gl")
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="en"):
            self.assertEqual(idioma.actual(), "gl")

    def test_instalacion_nova_segue_o_sistema_aínda_que_despois_haxa_rexistro(self):
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="en"):
            self.assertEqual(idioma.actual(), "en")
            (Path(self._tmp.name) / "datos_rexistro").mkdir()  # créase ao usar o programa
            self.assertEqual(idioma.actual(), "en")
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="gl"):
            self.assertEqual(idioma.actual(), "gl")  # sen idioma gardado, segue o sistema

    def test_a_variable_de_contorno_non_garda_nada(self):
        (Path(self._tmp.name) / "datos_rexistro").mkdir()
        with _en("gl"):
            self.assertEqual(idioma.actual(), "gl")
        self.assertIsNone(idioma.ler_preferencia("idioma"))

    def test_a_preferencia_gardada_sobrevive(self):
        for lingua in ("gl", "es", "en"):
            idioma.gardar(lingua)
            self.assertEqual(idioma.actual(), lingua)

    def test_preferencia_estragada_cae_ao_idioma_do_sistema(self):
        Path(idioma.FICHEIRO_PREFERENCIAS).write_text("{non é json", encoding="utf-8")
        with mock.patch.object(idioma, "idioma_do_sistema", return_value="en"):
            self.assertEqual(idioma.actual(), "en")

    def test_idioma_descoñecido_non_se_garda(self):
        with self.assertRaises(ValueError):
            idioma.gardar("fr")

    def test_a_variable_de_contorno_manda(self):
        idioma.gardar("es")
        with _en("gl"):
            self.assertEqual(idioma.actual(), "gl")


class TestSistema(unittest.TestCase):
    """Detección do idioma do sistema con contornos simulados."""

    def setUp(self):
        idioma.idioma_do_sistema.cache_clear()
        self.addCleanup(idioma.idioma_do_sistema.cache_clear)

    def _con(self, plataforma, **detectores):
        patches = [mock.patch.object(idioma.sys, "platform", plataforma)]
        patches += [mock.patch.object(idioma, nome, **cfg) for nome, cfg in detectores.items()]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        idioma.idioma_do_sistema.cache_clear()

    def test_windows(self):
        for langid, esperado in ((0x0C0A, "es"), (0x0456, "gl"), (0x0409, "en"), (0x040C, "en")):
            with self.subTest(langid=hex(langid)):
                ctypes_falso = mock.MagicMock()
                ctypes_falso.windll.kernel32.GetUserDefaultUILanguage.return_value = langid
                with mock.patch.object(idioma.sys, "platform", "win32"), \
                        mock.patch.dict(sys.modules, {"ctypes": ctypes_falso}):
                    idioma.idioma_do_sistema.cache_clear()
                    self.assertEqual(idioma.idioma_do_sistema(), esperado)

    def test_windows_en_ingles_con_formato_regional_castellano(self):
        """UI en inglés (o francés) pero formato regional es_ES: manda el idioma de la interfaz."""
        for langid in (0x0409, 0x040C):
            ctypes_falso = mock.MagicMock()
            ctypes_falso.windll.kernel32.GetUserDefaultUILanguage.return_value = langid
            with mock.patch.object(idioma.sys, "platform", "win32"), \
                    mock.patch.dict(sys.modules, {"ctypes": ctypes_falso}), \
                    mock.patch.dict(os.environ, {"LANG": "es_ES.UTF-8"}):
                idioma.idioma_do_sistema.cache_clear()
                self.assertEqual(idioma.idioma_do_sistema(), "en")

    def test_mac(self):
        for saida, esperado in (('(\n    "gl-ES",\n    "en-ES"\n)\n', "gl"), ('(\n    "es-ES"\n)\n', "es"),
                                ('(\n    "fr-FR",\n    "es-ES"\n)\n', "en"), ('(\n    "en-US"\n)\n', "en")):
            with self.subTest(saida=saida), mock.patch.object(idioma.sys, "platform", "darwin"), \
                    mock.patch.object(idioma.subprocess, "run", return_value=mock.Mock(stdout=saida)):
                idioma.idioma_do_sistema.cache_clear()
                self.assertEqual(idioma.idioma_do_sistema(), esperado)

    def test_locale(self):
        for valor, esperado in (("gl_ES.UTF-8", "gl"), ("es_MX.UTF-8", "es"), ("de_DE.UTF-8", "en"),
                                ("C", "en"), ("", "en")):
            with self.subTest(valor=valor), mock.patch.object(idioma.sys, "platform", "linux"), \
                    mock.patch.dict(os.environ, {"LANG": valor, "LANGUAGE": "", "LC_ALL": "", "LC_MESSAGES": ""}), \
                    mock.patch.object(idioma.locale, "getlocale", return_value=(None, None)):
                idioma.idioma_do_sistema.cache_clear()
                self.assertEqual(idioma.idioma_do_sistema(), esperado)

    def test_se_o_detector_falla_pasa_ao_seguinte_e_ao_final_en(self):
        with mock.patch.object(idioma.sys, "platform", "darwin"), \
                mock.patch.object(idioma.subprocess, "run", side_effect=OSError), \
                mock.patch.object(idioma, "_idioma_locale", side_effect=RuntimeError):
            idioma.idioma_do_sistema.cache_clear()
            self.assertEqual(idioma.idioma_do_sistema(), "en")


class TestCodigos(unittest.TestCase):
    def test_visible_e_canonico(self):
        self.assertEqual(idioma.codigo_visible("PERSOA_000007", "es"), "PERSONA_000007")
        self.assertEqual(idioma.codigo_visible("PERSOA_000007", "gl"), "PERSOA_000007")
        self.assertEqual(idioma.codigo_visible("PERSOA_000007", "en"), "PERSONA_000007")
        for codigo in ("PERSONA_000007", "PERSOA_000007", "ID_000007"):
            self.assertEqual(idioma.codigo_canonico(codigo), "PERSOA_000007")
        self.assertEqual(idioma.codigo_canonico("[DNI_NIE]"), "[DNI_NIE]")

    def test_codigos_dentro_dun_texto(self):
        texto = "PERSOA_000001 e PERSONA_000002 (ID_000003)."
        self.assertEqual(idioma.codigos_visibles_no_texto(texto, "es"),
                         "PERSONA_000001 e PERSONA_000002 (PERSONA_000003).")


class TestDocumentoSegundoOIdioma(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.rexistro = RexistroCorrespondencias(self._tmp.name)
        self.rexistro.definir_contrasinal_reversion(_CONTRASINAL)

    def tearDown(self):
        self._tmp.cleanup()

    def test_castelan(self):
        with _en("es"):
            anon, _ = anonimizar_texto(_TEXTO, self.rexistro)
        self.assertIn("PERSONA_000001", anon)
        self.assertNotIn("PERSOA_", anon)
        self.assertIn("[DIRECCIÓN]", anon)
        self.assertNotIn("Ferrándiz", anon)

    def test_galego(self):
        with _en("gl"):
            anon, _ = anonimizar_texto(_TEXTO, self.rexistro)
        self.assertIn("PERSOA_000001", anon)
        self.assertIn("[ENDEREZO]", anon)

    def test_a_mesma_persoa_leva_o_mesmo_numero_nos_dous_idiomas(self):
        with _en("gl"):
            anon_gl, _ = anonimizar_texto(_TEXTO, self.rexistro)
        with _en("es"):
            anon_es, _ = anonimizar_texto(_TEXTO, self.rexistro)
        self.assertIn("PERSOA_000001", anon_gl)
        self.assertIn("PERSONA_000001", anon_es)

    def test_reverter_acepta_os_dous_prefixos(self):
        with _en("es"):
            anonimizar_texto(_TEXTO, self.rexistro)
        for codigo in ("PERSONA_000001", "PERSOA_000001", " PERSONA_000001 "):
            dados = self.rexistro.reverter(codigo, "proba", _CONTRASINAL)
            self.assertIn("Manuel Ferrándiz Salcedo", dados["nomes"])

    def test_fusionar_con_codigos_en_castelan(self):
        with _en("es"):
            anonimizar_texto("Comparece Uxía Roel Salcedo.", self.rexistro)
            anon, informe = anonimizar_texto("Asina Uxía Roel Salcedo.", self.rexistro)
        persoa = informe["persoas"][0]
        self.assertTrue(persoa["marcado_para_revision"])
        self.assertEqual(persoa["posibles_coincidencias"], ["PERSONA_000001"])
        self.assertIn("PERSONA_000001", persoa["motivo"])
        self.rexistro.fusionar("PERSONA_000001", persoa["codigo"])
        dados = self.rexistro.reverter(persoa["codigo"], "proba", _CONTRASINAL)
        self.assertEqual(dados["codigo_actual"], "PERSOA_000001")


class TestTextos(unittest.TestCase):
    def test_os_tres_idiomas_teñen_as_mesmas_claves_e_marcadores(self):
        import string
        gl, es, en = idioma.textos("gl"), idioma.textos("es"), idioma.textos("en")
        self.assertEqual(set(gl), set(es))
        self.assertEqual(set(en), set(es))
        campos = lambda texto: {c[1] for c in string.Formatter().parse(texto) if c[1]}  # noqa: E731
        for clave in gl:
            self.assertEqual(campos(gl[clave]), campos(es[clave]), clave)
            self.assertEqual(campos(en[clave]), campos(es[clave]), clave)

    def test_idioma_descoñecido_non_falla_e_cae_a_en_e_es(self):
        self.assertEqual(idioma.textos("fr"), {})
        clave = next(iter(idioma.textos("en")))
        self.assertEqual(idioma.t(clave, "fr"), idioma.t(clave, "en"))
        self.assertEqual(idioma.t("clave.que.non.existe", "fr"), "clave.que.non.existe")

    def test_formatos_comun_t_non_falla_con_idioma_descoñecido(self):
        from anonimizador.formatos import _comun
        for lingua in ("en", "es", "gl"):
            self.assertEqual(set(_comun._TEXTOS[lingua]), set(_comun._TEXTOS["es"]))
        with mock.patch.object(idioma, "actual", return_value="fr"):
            self.assertEqual(_comun.t("diapositiva", n=3), "Slide 3")

    def test_as_claves_citadas_no_codigo_existen(self):
        """Unha clave sen texto saíría tal cal na pantalla."""
        src = Path(__file__).resolve().parents[1] / "src" / "anonimizador"
        catalogo = idioma.textos("gl")
        grupos = {c.split(".")[0] for c in catalogo}
        # tamén os grupos que só ten o anonimizador: unha cita deles quedaría sen texto
        grupos |= {"app", "auto", "comun", "confirmado", "contrasinal", "desktop", "exp", "inicio", "listado",
                   "pdf", "reverter", "web", "zip"}
        cita = re.compile(r"""\bt\(\s*["']((?:%s)\.[\w.]*\w)["']""" % "|".join(sorted(grupos)))
        citadas = {m for r in src.rglob("*") if r.suffix in (".py", ".html")
                   for m in cita.findall(r.read_text(encoding="utf-8"))}
        self.assertIn("web.fragmento_non_atopado", citadas)
        self.assertEqual(sorted(citadas - set(catalogo)), [])

    def test_mensaxes_coñecidas_tradúcense(self):
        self.assertEqual(idioma.traducir_mensaxe("contrasinal de reversión incorrecto", "es"),
                         "contraseña de reversión incorrecta")
        # str(KeyError(...)) vai entre comiñas
        self.assertEqual(idioma.traducir_mensaxe("'código descoñecido no rexistro: PERSONA_000009'", "es"),
                         "código desconocido en el registro: PERSONA_000009")
        self.assertEqual(idioma.traducir_mensaxe("contrasinal de reversión incorrecto", "gl"),
                         "contrasinal de reversión incorrecto")
        self.assertEqual(idioma.traducir_mensaxe("algo que non está no catálogo", "es"), "algo que non está no catálogo")


if __name__ == "__main__":
    unittest.main()
