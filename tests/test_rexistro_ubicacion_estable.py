"""INVARIANTE: o rexistro cifrado de correspondencias do Reductor vive SEMPRE en
`Documentos\\Reductor de tokens\\datos_rexistro` (desde a 1.4.0), tanto na Store
coma no instalador clásico, e as actualizacións e desinstalacións NUNCA o mudan
nin o borran.

Por que: o rexistro relaciona cada código (PERSOA_000001) co nome real; se un
instalador ou unha actualización traballa noutro cartafol, as persoas reciben
códigos DISTINTOS e xa non se pode reverter nin manter a coherencia entre
documentos xa anonimizados (caso real, 16/11/2026, no anonimizador).

Ata a 1.3.0 compartíase en `Documentos\\Anonimizador\\datos_rexistro`. Na fase
B3 (28/11/2026) pasou ao cartafol propio cunha migración que COPIA (nunca move)
e avisa (`rexistro_reductor`, probas en `test_migracion_rexistro`); estas
probas cambiáronse deliberadamente no mesmo commit. A orixe da migración
tampouco pode cambiar: é onde as versións anteriores deixaron os datos."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from anonimizador import arranque_conversor, conversor, rexistro_reductor


class TestUbicacionDoRexistro(unittest.TestCase):
    def test_o_cartafol_e_o_subcartafol_do_rexistro_non_cambian(self):
        self.assertEqual(arranque_conversor.NOME_CARTAFOL, "Reductor de tokens")
        ruta = conversor.rexistro_por_defecto()
        self.assertEqual(ruta.name, "datos_rexistro")
        self.assertEqual(ruta.parent.name, "Reductor de tokens")
        self.assertEqual(ruta.parent.parent, arranque_conversor.cartafol_documentos())

    def test_rexistro_propio_e_servizo_propio_no_chaveiro(self):
        # Rutas e nomes escritos enteiros a propósito.
        self.assertEqual(
            conversor.rexistro_por_defecto(),
            arranque_conversor.cartafol_documentos() / "Reductor de tokens" / "datos_rexistro",
        )
        self.assertEqual(rexistro_reductor.SERVIZO_CHAVEIRO, "reductor-de-tokens")
        self.assertEqual(rexistro_reductor.NUMERO_INICIAL, 500001)

    def test_a_orixe_da_migracion_e_o_rexistro_compartido_ata_a_1_3_0(self):
        self.assertEqual(
            rexistro_reductor.rexistro_antigo(),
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

    def test_os_textos_do_desinstalador_din_o_cartafol_propio(self):
        nsi = (RAIZ / "instalador/windows/instalador-conversor.nsi").read_text(encoding="utf-8")
        for texto in ("TXT_UN_FIN", "TXT_UN_BENVIDA"):
            (liña,) = [l for l in nsi.splitlines() if l.startswith(f"!insertmacro TEXTO {texto} ")]
            self.assertIn("Documentos\\Reductor de tokens", liña)
            self.assertNotIn("Anonimizador", liña)


if __name__ == "__main__":
    unittest.main()
