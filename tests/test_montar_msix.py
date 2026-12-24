"""Montaxe do cartafol do paquete MSIX (`instalador/msix/montar_msix.py`):
manifesto, versión do ficheiro `VERSION`, iconas e manual; e o fluxo que o
empaqueta só se lanza coa etiqueta `msix-v*`."""

import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
MONTAR = RAIZ / "instalador" / "msix" / "montar_msix.py"
_NS = {"m": "http://schemas.microsoft.com/appx/manifest/foundation/windows10"}
_PARAMETROS = "{http://schemas.microsoft.com/appx/manifest/uap/windows10/10}Parameters"


class TestMontarMsix(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.staging = Path(self._tmp.name) / "staging-windows"
        (self.staging / "runtime" / "python" / "Lib" / "site-packages").mkdir(parents=True)
        (self.staging / "runtime" / "python" / "pythonw.exe").write_bytes(b"MZ")
        for dll in ("msvcp140.dll", "vcruntime140.dll", "vcruntime140_1.dll"):
            (self.staging / "runtime" / "python" / dll).write_bytes(b"MZ")
        (self.staging / "anonimizador-xuridico").mkdir()
        (self.staging / "Iniciar-Conversor.vbs").write_text("lanzador clasico", encoding="utf-8")
        self.destino = Path(self._tmp.name) / "msix"

    def tearDown(self):
        self._tmp.cleanup()

    def montar(self, *sobran) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(MONTAR), str(self.staging), str(self.destino), *sobran],
                              capture_output=True, text=True)

    def test_arbore_co_manifesto_version_iconas_e_manual(self):
        resultado = self.montar()
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        version = (RAIZ / "VERSION").read_text(encoding="utf-8").strip() + ".0"
        esperado = (RAIZ / "instalador" / "msix" / "AppxManifest-conversor.xml").read_text(encoding="utf-8")
        self.assertEqual((self.destino / "AppxManifest.xml").read_text(encoding="utf-8"),
                         esperado.replace("{VERSION}", version))
        paquete = ET.parse(self.destino / "AppxManifest.xml").getroot()
        identidade = paquete.find("m:Identity", _NS)
        self.assertEqual(identidade.get("Version"), version)
        # A identidade que deu Partner Center: se cambia unha letra, a Store rexeita a actualización.
        self.assertEqual(identidade.get("Name"), "JosLuisLpezFontn.ConversordearchivosparaIA")
        self.assertEqual(identidade.get("Publisher"), "CN=D4ECC9E2-BE4E-46B0-A68D-EF12B55919C3")
        aplicacion = paquete.find("m:Applications/m:Application", _NS)
        self.assertEqual(aplicacion.get(_PARAMETROS), "-m anonimizador.arranque_conversor")
        self.assertEqual(paquete.find("m:Properties/m:DisplayName", _NS).text, "Reductor de tokens")
        for nome in ("Square44x44Logo.png", "Square150x150Logo.png", "StoreLogo.png", "Wide310x150Logo.png"):
            self.assertTrue((self.destino / "Assets" / nome).is_file(), nome)
        for manual in ("10-Manual-do-conversor.pdf", "es/10-Manual-del-conversor.pdf", "en/10-User-manual.pdf"):
            self.assertTrue((self.destino / "docs" / manual).is_file(), manual)
        self.assertFalse((self.destino / "Iniciar-Conversor.vbs").exists())
        pth = self.destino / "runtime" / "python" / "Lib" / "site-packages" / "anonimizador.pth"
        self.assertEqual(pth.read_text(encoding="ascii").strip(), "..\\..\\..\\..\\anonimizador-xuridico\\src")

    def test_sen_a_dll_de_visual_c_non_se_monta(self):
        (self.staging / "runtime" / "python" / "msvcp140.dll").unlink()
        resultado = self.montar()
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("msvcp140.dll", resultado.stderr)
        self.assertFalse(self.destino.exists())

    def test_xa_non_se_escolle_aplicacion(self):
        self.assertNotEqual(self.montar("anonimizador").returncode, 0)
        self.assertFalse(self.destino.exists())


class TestEmpaquetado(unittest.TestCase):
    def test_o_fluxo_msix_so_se_lanza_coa_etiqueta_msix_v(self):
        fluxo = (RAIZ / ".github" / "workflows" / "msix.yml").read_text(encoding="utf-8")
        disparadores = re.search(r"^on:\n(.*?)^jobs:", fluxo, re.M | re.S).group(1)
        self.assertEqual(disparadores.split(), ["push:", "tags:", "-", '"msix-v*"'])

    def test_o_paquete_non_leva_flask(self):
        guion = (RAIZ / "instalador" / "crear-paquetes.sh").read_text(encoding="utf-8")
        paquetes = re.search(r'^PAQUETES_COMUNS="([^"]+)"$', guion, re.M).group(1)
        self.assertNotIn("flask", paquetes.lower())

    def test_o_paquete_leva_click_que_spacy_importa_sen_declaralo(self):
        guion = (RAIZ / "instalador" / "crear-paquetes.sh").read_text(encoding="utf-8")
        paquetes = re.search(r'^PAQUETES_COMUNS="([^"]+)"$', guion, re.M).group(1)
        self.assertIn(" click==", paquetes)
        self.assertRegex((RAIZ / "requirements.txt").read_text(encoding="utf-8"), r"(?m)^click>=")


if __name__ == "__main__":
    unittest.main()
