"""Arranque do paquete MSIX (Microsoft Store): Tesseract do paquete e cartafol
de traballo en `Documentos`."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from anonimizador import arranque_conversor, pantalla_conversor


class TestArranqueDoConversor(unittest.TestCase):
    def test_entorno_de_tesseract(self):
        raiz = Path("paquete")
        with mock.patch.dict(os.environ, {"PATH": "orixinal"}):
            arranque_conversor.preparar_entorno(raiz)
            self.assertEqual(os.environ["TESSDATA_PREFIX"], str(raiz / "runtime" / "tesseract" / "tessdata"))
            self.assertTrue(os.environ["PATH"].startswith(str(raiz / "runtime" / "tesseract" / "bin")))
            self.assertTrue(os.environ["PATH"].endswith("orixinal"))

    def test_entorno_cartafol_propio_e_pantalla(self):
        """Cartafol de traballo propio, `Documentos/Reductor de tokens` (desde a 1.4.0)."""
        with tempfile.TemporaryDirectory() as tmp:
            raiz, documentos = Path(tmp) / "paquete", Path(tmp) / "Documentos"
            cwd = os.getcwd()
            try:
                with mock.patch.dict(os.environ, {"PATH": "orixinal"}), \
                        mock.patch.object(arranque_conversor, "raiz_instalacion", return_value=raiz), \
                        mock.patch.object(arranque_conversor, "cartafol_documentos", return_value=documentos), \
                        mock.patch.object(pantalla_conversor, "executar") as executar:
                    arranque_conversor.main()
                    self.assertEqual(os.environ["TESSDATA_PREFIX"], str(raiz / "runtime" / "tesseract" / "tessdata"))
                    self.assertEqual(Path(os.getcwd()).resolve(), (documentos / "Reductor de tokens").resolve())
            finally:
                os.chdir(cwd)
            executar.assert_called_once_with()

    def test_a_entrada_da_pantalla_usa_o_mesmo_cartafol(self):
        """O instalador clásico entra por `pantalla_conversor.main`: o mesmo cartafol ca a Store."""
        with tempfile.TemporaryDirectory() as tmp:
            documentos = Path(tmp) / "Documentos"
            cwd = os.getcwd()
            try:
                with mock.patch.object(arranque_conversor, "cartafol_documentos", return_value=documentos), \
                        mock.patch.object(pantalla_conversor, "executar") as executar:
                    pantalla_conversor.main()
                    self.assertEqual(Path(os.getcwd()).resolve(), (documentos / "Reductor de tokens").resolve())
            finally:
                os.chdir(cwd)
            executar.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
