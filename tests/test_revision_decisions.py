"""Revisión humana por DECISIÓNS no motor (`pipeline.aplicar_decisions`, a que
usa a pantalla do Reductor): o documento de saída xérase sempre a partir do
ORIXINAL e das decisións (quen revisa marca persoa / non persoa, engade o que
faltaba, xeneraliza ou borra un dato), así que conserva o formato. Casos de
motor traídos das probas da interface do anonimizador. Datos inventados."""
import os

# Estas probas escribíronse cos códigos en galego (PERSOA_...).
os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")
import sys
import tempfile
import unittest
from pathlib import Path

import fitz

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from anonimizador.pipeline import (
    aplicar_decisions,
    anonimizar_texto_detallado,
    cargar_documento_estruturado,
    gardar_documento_estruturado,
    ler_fragmentos,
)
from anonimizador.registry import RexistroCorrespondencias


def _texto_pdf(ruta) -> str:
    with fitz.open(str(ruta)) as d:
        return "\n".join(p.get_text() for p in d)


class TestRevisionPorDecisions(unittest.TestCase):
    TEXTO = "Comparece don Xoán Páez Veiga ante o xulgado. Vive en Rúa Real, e ten unha cadela chamada Fufa."

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.rexistro = RexistroCorrespondencias(str(self.dir / "rexistro"))

    def tearDown(self):
        self._tmp.cleanup()

    def _pdf(self) -> Path:
        ruta = self.dir / "doc.pdf"
        d = fitz.open()
        p = d.new_page()
        p.insert_text((72, 100), "Comparece don Xoán Páez Veiga ante o xulgado.", fontsize=11)
        p.insert_text((72, 130), "Vive en Rúa Real, e ten unha cadela chamada Fufa.", fontsize=11)
        d.save(str(ruta))
        return ruta

    def _txt(self) -> Path:
        ruta = self.dir / "doc.txt"
        ruta.write_text(self.TEXTO, encoding="utf-8")
        return ruta

    def _revisar(self, ruta: Path, descartados=(), fragmentos="") -> str:
        """Anonimiza, aplica as decisións e garda; devolve o texto da saída."""
        texto, contexto = cargar_documento_estruturado(str(ruta))
        _, _, subs = anonimizar_texto_detallado(texto, self.rexistro, contexto=contexto)
        self.assertIn("PERSOA_000001", [s[2] for s in subs])
        final, subs, _ = aplicar_decisions(
            texto, subs, self.rexistro, set(descartados), ler_fragmentos(fragmentos), contexto=contexto)
        saida = self.dir / ("doc.anonimizado" + ruta.suffix)
        if ruta.suffix == ".pdf":
            gardar_documento_estruturado(contexto, final, str(saida), subs)
            return _texto_pdf(saida)
        saida.write_text(final, encoding="utf-8")
        return final

    def test_marcar_non_e_persoa_deixa_o_texto_a_vista_e_o_pdf_sae(self):
        texto = self._revisar(self._pdf(), descartados=["PERSOA_000001"])
        self.assertIn("Xoán Páez Veiga", texto)
        self.assertNotIn("PERSOA_000001", texto)

    def test_manter_a_persoa_marcada_anonimiza(self):
        texto = self._revisar(self._pdf())
        self.assertNotIn("Xoán", texto)
        self.assertIn("PERSOA_000001", texto)

    def test_engadir_o_que_faltaba(self):
        texto = self._revisar(self._pdf(), fragmentos="Fufa")
        self.assertNotIn("Fufa", texto)
        self.assertNotIn("Xoán", texto)
        self.assertIn("PERSOA_000002", texto)

    def test_xeneralizar_un_dato_con_substituto(self):
        texto = self._revisar(self._pdf(), fragmentos="Rúa Real => [ENDEREZO]")
        self.assertNotIn("Rúa Real", texto)
        self.assertIn("[ENDEREZO]", texto)

    def test_borrar_cun_substituto_baleiro(self):
        texto = self._revisar(self._pdf(), fragmentos="ten unha cadela chamada Fufa. =>")
        self.assertNotIn("cadela", texto)
        self.assertNotIn("Xoán", texto)

    def test_txt_tamen_se_xera_das_decisions(self):
        texto = self._revisar(self._txt(), fragmentos="Fufa")
        self.assertNotIn("Fufa", texto)
        self.assertNotIn("Xoán", texto)

    def test_a_decision_queda_na_auditoria_do_rexistro(self):
        self._revisar(self._pdf(), descartados=["PERSOA_000001"])
        self.rexistro.descartar_por_humano("PERSOA_000001", "marcada coma non persoa na revisión")
        accions = [(e["accion"], e["codigo"]) for e in self.rexistro.ler_auditoria()]
        self.assertIn(("descartada_por_humano", "PERSOA_000001"), accions)

    def test_fragmento_que_non_esta_no_documento_non_cambia_nada(self):
        con = self._revisar(self._txt(), fragmentos="Zarzalejo")
        self.assertNotIn("PERSOA_000002", con)
        self.assertIn("Fufa", con)


if __name__ == "__main__":
    unittest.main()
