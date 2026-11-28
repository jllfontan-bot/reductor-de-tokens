"""Sesións de revisión pendentes no rexistro (`registry.gardar_sesion`): o
motor cífraas coa mesma clave ca o rexistro, nunca en claro. Caso de motor
traído das probas da interface do anonimizador. Datos inventados."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from anonimizador.registry import RexistroCorrespondencias


class TestSesionsPersistentesEnDisco(unittest.TestCase):
    def test_sesion_pendente_queda_cifrada_en_disco(self):
        with tempfile.TemporaryDirectory() as tmp:
            rexistro = RexistroCorrespondencias(tmp)
            datos = {"informe": {"persoas": [{"nomes": ["Manuel Ferrándiz Salcedo"], "dni": "30014811Z"}]}}
            rexistro.gardar_sesion("proba", datos)

            binario = (Path(tmp) / "sesions.enc").read_bytes()
            self.assertNotIn(b"Manuel Ferr", binario)
            self.assertNotIn(b"30014811", binario)
            self.assertEqual(RexistroCorrespondencias(tmp).ler_sesions_pendentes(), {"proba": datos})
            rexistro.eliminar_sesion("proba")
            self.assertEqual(rexistro.ler_sesions_pendentes(), {})


if __name__ == "__main__":
    unittest.main()
