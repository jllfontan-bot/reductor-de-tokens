"""INVARIANTE: o rexistro cifrado de correspondencias vive SEMPRE en
`Documentos\\Anonimizador\\datos_rexistro`, tanto na Store coma no instalador
clásico, e as actualizacións e desinstalacións NUNCA o mudan nin o borran.

Por que: o rexistro relaciona cada código (PERSOA_000001) co nome real; se un
instalador ou unha actualización traballa noutro cartafol, as persoas reciben
códigos DISTINTOS e xa non se pode reverter nin manter a coherencia entre
documentos xa anonimizados (caso real, 16/11/2026, no anonimizador).

O Reductor de tokens comparte este rexistro co Anonimizador (decisión D6,
28/11/2026: sen rexistro propio nin migración; ver «Contrato do rexistro» en
`MOTOR.md`). Se algún día cambia, faise con migración que COPIE (nunca mova) e
cun aviso, e estas probas cámbianse deliberadamente no mesmo cambio."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from anonimizador import arranque_conversor, conversor


class TestUbicacionDoRexistro(unittest.TestCase):
    def test_o_cartafol_e_o_subcartafol_do_rexistro_non_cambian(self):
        self.assertEqual(arranque_conversor.NOME_CARTAFOL, "Anonimizador")
        ruta = conversor.rexistro_por_defecto()
        self.assertEqual(ruta.name, "datos_rexistro")
        self.assertEqual(ruta.parent.name, "Anonimizador")
        self.assertEqual(ruta.parent.parent, arranque_conversor.cartafol_documentos())

    def test_o_reductor_usa_o_mesmo_rexistro_ca_o_anonimizador(self):
        # D6: un só rexistro para os dous programas. A ruta escríbese enteira:
        # é a que usa o anonimizador, que xa non está neste repo.
        self.assertEqual(
            conversor.rexistro_por_defecto(),
            arranque_conversor.cartafol_documentos() / "Anonimizador" / "datos_rexistro",
        )


class TestLanzadorClasico(unittest.TestCase):
    def setUp(self):
        self.vbs = (RAIZ / "instalador/windows/Iniciar-Conversor.vbs").read_text(encoding="ascii")
        self.codigo = "\n".join(l for l in self.vbs.splitlines() if not l.lstrip().startswith("'"))

    def test_entra_pola_pantalla_que_fixa_o_cartafol(self):
        self.assertIn("-m anonimizador.pantalla_conversor", self.codigo)

    def test_non_traballa_en_localappdata(self):
        self.assertNotIn("LOCALAPPDATA", self.codigo.upper())
        self.assertNotIn("datos_rexistro", self.codigo)

    def test_a_entrada_da_store_e_arranque_conversor(self):
        manifesto = (RAIZ / "instalador/msix/AppxManifest-conversor.xml").read_text(encoding="utf-8")
        self.assertIn('uap10:Parameters="-m anonimizador.arranque_conversor"', manifesto)


class TestDesinstaladorClasico(unittest.TestCase):
    def test_nunca_borra_documentos(self):
        nsi = (RAIZ / "instalador/windows/instalador-conversor.nsi").read_text(encoding="utf-8")
        lineas = [l for l in nsi.splitlines() if not l.lstrip().startswith(";")]
        borrados = [l for l in lineas if re.search(r"\b(RMDir|Delete)\b", l)]
        self.assertTrue(borrados)
        for linea in borrados:
            self.assertNotRegex(linea, r"(?i)Documentos|\$DOCUMENTS|\$PROFILE\\Documents", linea)


if __name__ == "__main__":
    unittest.main()
