"""Caso de motor traído de `test_progreso_e_explorador` do anonimizador (o
resto daquel ficheiro proba a web, o explorador e a xanela). Datos inventados."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


class TestDniConPuntosNoPdf(unittest.TestCase):
    def test_pdf_con_dni_con_puntos_e_letra_na_liña_seguinte_queda_sen_dni(self):
        import fitz

        from anonimizador.pipeline import anonimizar_e_gardar
        from anonimizador.registry import RexistroCorrespondencias

        with tempfile.TemporaryDirectory() as tmp:
            entrada, saida = Path(tmp) / "escrito.pdf", Path(tmp) / "escrito.anonimizado.pdf"
            d = fitz.open()
            p = d.new_page()
            p.insert_text((72, 100), "Doña Ana Pérez Gómez, con DNI 12.345.678-", fontsize=11)
            p.insert_text((72, 118), "V, vecina de Lugo, y don Luis Roel Salcedo con DNI 87.654.321-G.", fontsize=11)
            d.save(str(entrada))
            anonimizar_e_gardar(str(entrada), str(saida), RexistroCorrespondencias(str(Path(tmp) / "reg")))
            texto = fitz.open(str(saida))[0].get_text()
        self.assertNotRegex(texto, r"\d{2}\.\d{3}\.\d{3}")
        self.assertNotIn("12.345.678", texto)
        self.assertNotIn("87.654.321", texto)


if __name__ == "__main__":
    unittest.main()
