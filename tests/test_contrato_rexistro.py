"""Contrato do rexistro compartido co Anonimizador (decisión D6, 28/11/2026).

Os dous programas escriben no MESMO rexistro cifrado e a Store actualiza cada
un pola súa conta, así que poden convivir versións distintas no mesmo equipo
(ver «Contrato do rexistro» en `MOTOR.md`):

1. `registry.py` idéntico nos dous repos: o seu SHA-256 ten que ser o anotado
   en `MOTOR.md` (e no repo do Anonimizador, o mesmo).
2. O Reductor abre o rexistro coma o Anonimizador: entrada
   `anonimizador-xuridico` do chaveiro e persoas numeradas desde 1.
3. Ao gardar consérvanse os campos que esta versión non coñece, para que non
   borre o que engadiu unha versión máis nova.

Datos inventados e chaveiro FALSO en memoria: ningunha proba toca o chaveiro
do sistema nin `Documentos`."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from anonimizador import registry as registry_mod
from anonimizador.registry import RexistroCorrespondencias
from anonimizador.resolution import Grupo

_CONTRASINAL = "contrasinal-de-proba-1234"
_NOME = "Xoán Inventado Pereira"  # persoa inventada
_DNI = "00000001R"


class _ChaveiroFalso:
    def __init__(self):
        self.almacen = {}
        self.chamadas = []

    def get_password(self, servizo, id_):
        self.chamadas.append(("get", servizo, id_))
        return self.almacen.get((servizo, id_))

    def set_password(self, servizo, id_, valor):
        self.chamadas.append(("set", servizo, id_))
        self.almacen[(servizo, id_)] = valor


class TestRegistryIdenticoNosDousRepos(unittest.TestCase):
    def test_o_hash_e_o_anotado_en_motor_md(self):
        motor = (RAIZ / "MOTOR.md").read_text(encoding="utf-8")
        anotado = re.findall(r"`registry\.py` SHA-256: `([0-9a-f]{64})`", motor)
        self.assertEqual(len(anotado), 1, "MOTOR.md ten que anotar un só hash de registry.py")
        actual = hashlib.sha256((RAIZ / "src/anonimizador/registry.py").read_bytes()).hexdigest()
        self.assertEqual(
            actual, anotado[0],
            "registry.py cambiou: é un contrato co Anonimizador (D6). Cámbiao igual nos dous repos e anota o hash "
            "novo en MOTOR.md.",
        )


class _Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name) / "Anonimizador" / "datos_rexistro"
        self.chaveiro = _ChaveiroFalso()
        for parche in (mock.patch.object(registry_mod, "keyring", self.chaveiro),
                       mock.patch.object(registry_mod, "_KEYRING_DISPONIBLE", True)):
            parche.start()
            self.addCleanup(parche.stop)


class TestAbreComaOAnonimizador(_Base):
    def test_o_codigo_non_pasa_servizo_nin_numeracion_propios(self):
        # Fóra de registry.py, ningún módulo do Reductor escolle outro servizo
        # do chaveiro nin outra numeración: os valores por defecto son os do
        # Anonimizador.
        for ruta in sorted((RAIZ / "src/anonimizador").rglob("*.py")):
            if ruta.name == "registry.py":
                continue
            with self.subTest(ficheiro=ruta.name):
                codigo = ruta.read_text(encoding="utf-8")
                self.assertNotIn("servizo_chaveiro", codigo)
                self.assertNotIn("numero_minimo", codigo)

    def test_valores_por_defecto(self):
        rexistro = RexistroCorrespondencias(self.dir, usar_chaveiro=True)
        marcador = (self.dir / "clave.chaveiro").read_text(encoding="utf-8")
        self.assertIn("Servizo: anonimizador-xuridico\n", marcador)
        self.assertEqual(list(self.chaveiro.almacen), [("anonimizador-xuridico", str(self.dir.resolve()))])
        codigo, *_ = rexistro.resolver_ou_crear(Grupo(representante=_NOME, dni=_DNI))
        self.assertEqual(codigo, "PERSOA_000001")

    def test_abre_un_rexistro_anterior_sen_liña_servizo(self):
        """Os marcadores anteriores ao 28/11/2026 (Anonimizador ata a 1.1.x e
        Reductor ata a 1.3.0) só levan o identificador."""
        rexistro = RexistroCorrespondencias(self.dir, usar_chaveiro=True)
        rexistro.resolver_ou_crear(Grupo(representante=_NOME, dni=_DNI))
        rexistro.definir_contrasinal_reversion(_CONTRASINAL)
        (self.dir / "clave.chaveiro").write_text(
            "A clave de cifrado deste rexistro gárdase no chaveiro do sistema operativo (macOS Keychain / "
            f"Windows Credential Manager), NON neste cartafol.\nIdentificador: {self.dir.resolve()}\n",
            encoding="utf-8")
        self.chaveiro.chamadas.clear()
        datos = RexistroCorrespondencias(self.dir).reverter("PERSOA_000001", "proba", _CONTRASINAL)
        self.assertEqual(datos["nomes"], [_NOME])
        self.assertEqual(self.chaveiro.chamadas, [("get", "anonimizador-xuridico", str(self.dir.resolve()))])

    def test_rexeita_un_servizo_fora_da_lista_sen_consultar_o_chaveiro(self):
        RexistroCorrespondencias(self.dir, usar_chaveiro=True)
        marcador = self.dir / "clave.chaveiro"
        marcador.write_text(re.sub(r"(?m)^Servizo: .*$", "Servizo: outro-programa",
                                   marcador.read_text(encoding="utf-8")), encoding="utf-8")
        self.chaveiro.chamadas.clear()
        with self.assertRaises(RuntimeError):
            RexistroCorrespondencias(self.dir)
        self.assertEqual(self.chaveiro.chamadas, [])


class TestCamposDescoñecidos(_Base):
    """Unha versión máis nova (do Reductor ou do Anonimizador) pode engadir
    campos ao rexistro cifrado; esta non os coñece, pero non os borra."""

    def _estado_en_disco(self, rexistro: RexistroCorrespondencias) -> dict:
        return json.loads(rexistro._fernet.decrypt((self.dir / "rexistro.enc").read_bytes()).decode("utf-8"))

    def test_conservanse_ao_gardar(self):
        rexistro = RexistroCorrespondencias(self.dir, usar_chaveiro=True)
        codigo, *_ = rexistro.resolver_ou_crear(Grupo(representante=_NOME, dni=_DNI))
        # Coma se outra versión, noutro proceso, engadise campos novos.
        estado = self._estado_en_disco(rexistro)
        estado["campo_dunha_version_nova"] = {"calquera": [1, 2, 3]}
        estado["persoas"][codigo]["campo_novo_da_persoa"] = "valor inventado"
        (self.dir / "rexistro.enc").write_bytes(rexistro._fernet.encrypt(json.dumps(estado).encode("utf-8")))

        # Esta versión le (refresca desde disco) e garda tres cousas distintas.
        rexistro.resolver_ou_crear(Grupo(representante="Uxía Inventada Souto"))
        rexistro.resolver_ou_crear(Grupo(representante="Xoán Inventado", dni=_DNI))
        rexistro.definir_contrasinal_reversion(_CONTRASINAL)

        gardado = self._estado_en_disco(rexistro)
        self.assertEqual(gardado["campo_dunha_version_nova"], {"calquera": [1, 2, 3]})
        self.assertEqual(gardado["persoas"][codigo]["campo_novo_da_persoa"], "valor inventado")
        self.assertEqual(len(gardado["persoas"]), 2)
        self.assertIn("contrasinal_reversion", gardado)
        # E outra instancia (o outro programa) tamén os ve.
        self.assertEqual(self._estado_en_disco(RexistroCorrespondencias(self.dir))["campo_dunha_version_nova"],
                         {"calquera": [1, 2, 3]})


if __name__ == "__main__":
    unittest.main()
