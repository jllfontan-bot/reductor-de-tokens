"""A versión do ficheiro `VERSION` e a que amosa o programa (`conversor.VERSION`) son a mesma."""

import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from anonimizador import conversor


class TestVersion(unittest.TestCase):
    def test_o_ficheiro_version_coincide_co_programa(self):
        self.assertEqual((RAIZ / "VERSION").read_text(encoding="utf-8").strip(), conversor.VERSION)


if __name__ == "__main__":
    unittest.main()
