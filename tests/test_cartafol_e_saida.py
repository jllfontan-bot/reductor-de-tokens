"""Cartafol de saída distinto do orixinal (`ruta_saida_por_defecto`) e
ficheiros soportados dentro dun cartafol (`listar_ficheiros_soportados`)."""
import os

# Estas probas escribíronse coa interface e os códigos en galego (PERSOA_...).
os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from anonimizador.pipeline import listar_ficheiros_soportados, ruta_saida_por_defecto
from anonimizador.registry import RexistroCorrespondencias


class TestRutaSaidaConCartafol(unittest.TestCase):
    def test_sen_cartafol_saida_mantén_o_comportamento_de_sempre(self):
        self.assertEqual(
            ruta_saida_por_defecto("/casos/doc1.txt"),
            str(Path("/casos/doc1.anonimizado.txt")),
        )
        self.assertEqual(
            ruta_saida_por_defecto("/casos/escrito.docx"),
            str(Path("/casos/escrito.anonimizado.docx")),
        )

    def test_con_cartafol_saida_vai_aí_en_vez_de_canda_o_orixinal(self):
        self.assertEqual(
            ruta_saida_por_defecto("/casos/doc1.txt", "/saidas"),
            str(Path("/saidas/doc1.anonimizado.txt")),
        )

    def test_con_cartafol_saida_conserva_extension_docx(self):
        self.assertEqual(
            ruta_saida_por_defecto("/casos/escrito.docx", "/saidas"),
            str(Path("/saidas/escrito.anonimizado.docx")),
        )


class TestListarFicheirosSoportados(unittest.TestCase):
    def test_non_volve_procesar_os_resultados_dunha_pasada_anterior(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "demanda.txt").write_text("x")
            (d / "demanda.anonimizado.txt").write_text("x")
            (d / "escrito.docx").write_bytes(b"x")
            (d / "escrito.anonimizado.docx").write_bytes(b"x")
            (d / "Informe.ANONIMIZADO.pdf").write_bytes(b"x")
            soportados, omitidos = listar_ficheiros_soportados(str(d))
        self.assertEqual([Path(f).name for f in soportados], ["demanda.txt", "escrito.docx"])
        self.assertEqual(
            sorted(Path(f).name for f in omitidos),
            ["Informe.ANONIMIZADO.pdf", "demanda.anonimizado.txt", "escrito.anonimizado.docx"],
        )

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_atopa_soportados_e_omite_o_resto_recursivamente(self):
        (self.dir / "doc1.txt").write_text("ola", encoding="utf-8")
        subcartafol = self.dir / "sub"
        subcartafol.mkdir()
        (subcartafol / "doc2.txt").write_text("ola de novo", encoding="utf-8")
        (subcartafol / "plano.dwg").write_bytes(b"\x00\x01")

        soportados, omitidos = listar_ficheiros_soportados(str(self.dir))

        nomes_soportados = {Path(p).name for p in soportados}
        nomes_omitidos = {Path(p).name for p in omitidos}
        self.assertEqual(nomes_soportados, {"doc1.txt", "doc2.txt"})
        self.assertEqual(nomes_omitidos, {"plano.dwg"})


if __name__ == "__main__":
    unittest.main()
