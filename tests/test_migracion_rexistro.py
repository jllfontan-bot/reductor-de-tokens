"""Rexistro propio do Reductor e migración desde o compartido (fase B3).

Ata a 1.3.0 o Reductor usaba `Documentos/Anonimizador/datos_rexistro` (servizo
`anonimizador-xuridico` no chaveiro); desde a 1.4.0 ten o seu en
`Documentos/Reductor de tokens/datos_rexistro` (servizo `reductor-de-tokens`) e
a primeira vez cópiao do compartido (`rexistro_reductor`).

Todo con datos inventados, nun `Documentos` temporal e cun chaveiro FALSO en
memoria: ningunha proba le nin escribe o `Documentos` real nin o chaveiro do
sistema."""
import os

os.environ.setdefault("ANONIMIZADOR_IDIOMA", "gl")

import errno
import io
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from anonimizador import arranque_conversor, cli_conversor, conversor, pantalla_conversor, rexistro_reductor
from anonimizador import registry as registry_mod
from anonimizador.registry import RexistroCorrespondencias
from anonimizador.resolution import Grupo

_CONTRASINAL = "contrasinal-de-proba-1234"
# Persoas inventadas.
_PERSOAS = [("Xoán Inventado Pereira", "00000001R"), ("Uxía Ficticia Bermúdez", "00000002W"),
            ("Brais Imaxinario Souto", None)]


class _ChaveiroFalso:
    """Chaveiro en memoria que lembra as chamadas."""

    def __init__(self):
        self.almacen = {}
        self.chamadas = []

    def get_password(self, servizo, id_):
        self.chamadas.append(("get", servizo, id_))
        return self.almacen.get((servizo, id_))

    def set_password(self, servizo, id_, valor):
        self.chamadas.append(("set", servizo, id_))
        self.almacen[(servizo, id_)] = valor

    def delete_password(self, servizo, id_):
        self.chamadas.append(("delete", servizo, id_))
        self.almacen.pop((servizo, id_), None)


def _instantanea(cartafol: Path) -> dict:
    """Ruta relativa -> bytes de todos os ficheiros (byte a byte)."""
    return {str(p.relative_to(cartafol)): p.read_bytes() for p in sorted(cartafol.rglob("*")) if p.is_file()}


class _Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.documentos = Path(self._tmp.name) / "Documentos"
        self.documentos.mkdir()
        self.orixe = self.documentos / "Anonimizador" / "datos_rexistro"
        self.destino = self.documentos / "Reductor de tokens" / "datos_rexistro"
        self.chaveiro = _ChaveiroFalso()
        for parche in (mock.patch.object(arranque_conversor, "cartafol_documentos", return_value=self.documentos),
                       mock.patch.object(registry_mod, "keyring", self.chaveiro),
                       mock.patch.object(registry_mod, "_KEYRING_DISPONIBLE", True)):
            parche.start()
            self.addCleanup(parche.stop)
        self.addCleanup(self._tmp.cleanup)

    def _crear_orixe(self, usar_chaveiro=True, sesion=True) -> dict:
        """Rexistro compartido coma o deixa a 1.3.0 (ou o Anonimizador): tres
        persoas, contrasinal de reversión e unha revisión pendente."""
        rexistro = RexistroCorrespondencias(self.orixe, usar_chaveiro=usar_chaveiro)
        codigos = {}
        for nome, dni in _PERSOAS:
            codigo, *_ = rexistro.resolver_ou_crear(Grupo(representante=nome, dni=dni))
            codigos[nome] = codigo
        rexistro.definir_contrasinal_reversion(_CONTRASINAL)
        if sesion:
            rexistro.gardar_sesion("sesion-1", {"documento": "inventado.docx"})
        return codigos

    def _sen_provisionais(self):
        self.assertEqual(list(self.destino.parent.glob("datos_rexistro.copiando-*")), [])


class TestCopia(_Base):
    def test_copia_o_rexistro_e_reverte_os_mesmos_codigos(self):
        codigos = self._crear_orixe()
        rexistro, aviso = rexistro_reductor.abrir()
        self.assertEqual(rexistro.directorio, self.destino)
        self.assertIsNotNone(aviso)
        for nome, _ in _PERSOAS:
            datos = rexistro.reverter(codigos[nome], "proba", _CONTRASINAL)
            self.assertEqual(datos["nomes"], [nome])
        self.assertEqual(sorted(codigos.values()), ["PERSOA_000001", "PERSOA_000002", "PERSOA_000003"])
        # A auditoría vén do orixinal e leva a copia anotada.
        accions = [e["accion"] for e in rexistro.ler_auditoria()]
        self.assertIn("crear_con_dni", accions)
        self.assertIn("copia_do_rexistro_compartido", accions)
        self._sen_provisionais()

    def test_non_copia_as_revisions_pendentes(self):
        self._crear_orixe()
        rexistro, _ = rexistro_reductor.abrir()
        self.assertTrue((self.orixe / "sesions.enc").exists())
        self.assertFalse((self.destino / "sesions.enc").exists())
        self.assertEqual(rexistro.ler_sesions_pendentes(), {})

    def test_o_orixinal_queda_identico_byte_a_byte(self):
        self._crear_orixe()
        antes = _instantanea(self.orixe)
        entrada_orixinal = dict(self.chaveiro.almacen)
        rexistro, _ = rexistro_reductor.abrir()
        rexistro.resolver_ou_crear(Grupo(representante="Persoa Nova Inventada"))
        rexistro.definir_contrasinal_reversion("outro-contrasinal-5678", _CONTRASINAL)
        rexistro_reductor.abrir()  # segunda apertura
        self.assertEqual(_instantanea(self.orixe), antes)
        # A entrada orixinal do chaveiro segue igual e nunca se escribiu nin borrou.
        for clave, valor in entrada_orixinal.items():
            self.assertEqual(self.chaveiro.almacen[clave], valor)
        escrituras = [c for c in self.chaveiro.chamadas if c[0] in ("set", "delete") and c[1] == "anonimizador-xuridico"]
        self.assertEqual(escrituras, [("set", "anonimizador-xuridico", str(self.orixe.resolve()))])  # a de cando se creou

    def test_entrada_nova_no_chaveiro_e_marcador_co_servizo(self):
        self._crear_orixe()
        sets_antes = len([c for c in self.chaveiro.chamadas if c[0] == "set"])
        rexistro, _ = rexistro_reductor.abrir()
        self.assertEqual(rexistro.orixe_clave, "chaveiro_sistema")
        self.assertFalse((self.destino / "clave.key").exists())
        marcador = (self.destino / "clave.chaveiro").read_text(encoding="utf-8")
        self.assertIn("Servizo: reductor-de-tokens\n", marcador)
        self.assertIn(f"Identificador: {self.destino.resolve()}\n", marcador)
        novas = [c for c in self.chaveiro.chamadas[sets_antes:] if c[0] == "set"]
        self.assertEqual([(c[1], c[2]) for c in novas], [("reductor-de-tokens", str(self.destino.resolve()))])
        self.assertIn(("reductor-de-tokens", str(self.destino.resolve())), self.chaveiro.almacen)
        self.assertIn(("anonimizador-xuridico", str(self.orixe.resolve())), self.chaveiro.almacen)
        # O valor do marcador non é a clave.
        for valor in self.chaveiro.almacen.values():
            self.assertNotIn(valor, marcador)

    def test_orixinal_con_clave_en_ficheiro(self):
        self._crear_orixe(usar_chaveiro=False)
        antes = _instantanea(self.orixe)
        rexistro, aviso = rexistro_reductor.abrir()
        self.assertTrue(aviso)
        self.assertEqual(rexistro.reverter("PERSOA_000001", "proba", _CONTRASINAL)["nomes"], [_PERSOAS[0][0]])
        self.assertEqual(_instantanea(self.orixe), antes)

    def test_marcador_antigo_sen_liña_servizo(self):
        """Os marcadores anteriores ao 28/11/2026 non din o servizo: son de `anonimizador-xuridico`."""
        self._crear_orixe()
        marcador = self.orixe / "clave.chaveiro"
        marcador.write_text("".join(l for l in marcador.read_text(encoding="utf-8").splitlines(True)
                                    if not l.startswith("Servizo:")), encoding="utf-8")
        rexistro, aviso = rexistro_reductor.abrir()
        self.assertTrue(aviso)
        self.assertEqual(rexistro.reverter("PERSOA_000002", "proba", _CONTRASINAL)["nomes"], [_PERSOAS[1][0]])

    def test_a_segunda_apertura_non_volve_copiar(self):
        self._crear_orixe()
        rexistro_reductor.abrir()
        RexistroCorrespondencias(self.orixe).resolver_ou_crear(Grupo(representante="Despois Da Copia"))
        rexistro, aviso = rexistro_reductor.abrir()
        self.assertIsNone(aviso)
        with self.assertRaises(KeyError):
            rexistro.reverter("PERSOA_000004", "proba", _CONTRASINAL)

    def test_sen_rexistro_compartido_crea_un_novo_sen_aviso(self):
        rexistro, aviso = rexistro_reductor.abrir()
        self.assertIsNone(aviso)
        self.assertFalse(self.orixe.parent.exists())
        self.assertIn("Servizo: reductor-de-tokens\n", (self.destino / "clave.chaveiro").read_text(encoding="utf-8"))

    def test_un_rexistro_escollido_non_se_migra(self):
        self._crear_orixe()
        propio = Path(self._tmp.name) / "outro"
        rexistro, aviso = rexistro_reductor.abrir(propio, usar_chaveiro=False)
        self.assertIsNone(aviso)
        self.assertFalse(self.destino.exists())
        self.assertFalse(rexistro.ten_contrasinal_reversion())
        self.assertFalse((propio / "rexistro.enc").exists())

    def test_sen_chaveiro_garda_a_clave_en_ficheiro(self):
        self._crear_orixe()
        rexistro, aviso = rexistro_reductor.abrir(usar_chaveiro=False)
        self.assertTrue(aviso)
        self.assertEqual(rexistro.orixe_clave, "ficheiro")
        self.assertFalse((self.destino / "clave.chaveiro").exists())
        if os.name != "nt":
            self.assertEqual((self.destino / "clave.key").stat().st_mode & 0o777, 0o600)


class TestAviso(_Base):
    def test_texto_do_aviso(self):
        self._crear_orixe()
        _, aviso = rexistro_reductor.abrir()
        self.assertIn(str(self.destino), aviso)
        self.assertIn(str(self.orixe), aviso)
        self.assertIn("PERSOA_500001", aviso)
        self.assertNotIn("Anonimizador xurídico", aviso)

    def test_aviso_en_castelan(self):
        self._crear_orixe()
        with mock.patch.dict(os.environ, {"ANONIMIZADOR_IDIOMA": "es"}):
            _, aviso = rexistro_reductor.abrir()
        self.assertIn("PERSONA_500001", aviso)
        self.assertIn("propio registro", aviso)

    def test_aviso_na_liña_de_ordes(self):
        self._crear_orixe()
        entrada = Path(self._tmp.name) / "inventado.txt"
        entrada.write_text("Texto inventado.", encoding="utf-8")
        saida = io.StringIO()
        with mock.patch.object(cli_conversor.conversor, "converter",
                               return_value=conversor.Resultado(saidas=[str(entrada) + ".md"])) as converter, \
                redirect_stdout(saida):
            self.assertEqual(cli_conversor.main([str(entrada), "--anonimizar"]), 0)
        self.assertIn("propio rexistro de correspondencias", saida.getvalue())
        self.assertIn(str(self.orixe), saida.getvalue())
        self.assertEqual(converter.call_args.kwargs["rexistro"].directorio, self.destino)
        # Segunda vez, sen aviso.
        saida = io.StringIO()
        with mock.patch.object(cli_conversor.conversor, "converter",
                               return_value=conversor.Resultado(saidas=[str(entrada) + ".md"])), \
                redirect_stdout(saida):
            cli_conversor.main([str(entrada), "--anonimizar"])
        self.assertNotIn("propio rexistro de correspondencias", saida.getvalue())

    def test_aviso_na_pantalla(self):
        self._crear_orixe()
        entrada = Path(self._tmp.name) / "inventado.txt"
        entrada.write_text("Texto inventado.", encoding="utf-8")
        eventos = []
        api = pantalla_conversor.Api(emitir=lambda e, d: eventos.append((e, d)))
        with mock.patch.object(pantalla_conversor.conversor, "converter", return_value=conversor.Resultado()):
            api.converter({"rutas": [str(entrada)], "anonimizar": True, "modo": "automatico"})
            api._fio.join(30)
        evento, datos = eventos[-1]
        self.assertEqual(evento, "rematado")
        self.assertIn("propio rexistro de correspondencias", datos["aviso_rexistro"])
        self.assertIn("d.aviso_rexistro", pantalla_conversor.html())


class TestFallo(_Base):
    def _comprobar_sen_rexistro(self, antes: dict):
        self.assertFalse(self.destino.exists() and any(self.destino.iterdir()))
        self._sen_provisionais()
        self.assertEqual(_instantanea(self.orixe), antes)
        self.assertFalse([c for c in self.chaveiro.almacen if c[0] == "reductor-de-tokens"])

    def test_clave_non_atopada(self):
        self._crear_orixe()
        antes = _instantanea(self.orixe)
        self.chaveiro.almacen.clear()
        with self.assertRaises(rexistro_reductor.MigracionFallida) as erro:
            rexistro_reductor.abrir()
        self.assertIn("non se atopou a clave", str(erro.exception))
        self.assertIn("sen anonimizar", str(erro.exception))
        self._comprobar_sen_rexistro(antes)

    def test_disco_cheo(self):
        self._crear_orixe()
        antes = _instantanea(self.orixe)
        orixinal = shutil.copyfile
        chamadas = []

        def copia_que_enche(fonte, destino, *a, **k):
            chamadas.append(fonte)
            if len(chamadas) == 2:
                raise OSError(errno.ENOSPC, "No space left on device")
            return orixinal(fonte, destino, *a, **k)

        with mock.patch.object(rexistro_reductor.shutil, "copyfile", copia_que_enche), \
                self.assertRaises(rexistro_reductor.MigracionFallida):
            rexistro_reductor.abrir()
        self._comprobar_sen_rexistro(antes)
        # Resolto o problema, a seguinte apertura copia.
        rexistro, aviso = rexistro_reductor.abrir()
        self.assertTrue(aviso)
        self.assertEqual(rexistro.reverter("PERSOA_000003", "proba", _CONTRASINAL)["nomes"], [_PERSOAS[2][0]])

    def test_fallo_ao_renomear_borra_a_entrada_nova(self):
        self._crear_orixe()
        antes = _instantanea(self.orixe)
        with mock.patch.object(Path, "rename", side_effect=OSError("renomeamento imposible (simulado)")), \
                self.assertRaises(rexistro_reductor.MigracionFallida):
            rexistro_reductor.abrir()
        self._comprobar_sen_rexistro(antes)
        self.assertIn(("delete", "reductor-de-tokens", str(self.destino.resolve())), self.chaveiro.chamadas)

    def test_servizo_descoñecido_no_orixinal(self):
        self._crear_orixe()
        marcador = self.orixe / "clave.chaveiro"
        marcador.write_text(marcador.read_text(encoding="utf-8").replace(
            "Servizo: anonimizador-xuridico", "Servizo: outro-programa"), encoding="utf-8")
        antes = _instantanea(self.orixe)
        self.chaveiro.chamadas.clear()
        with self.assertRaises(rexistro_reductor.MigracionFallida) as erro:
            rexistro_reductor.abrir()
        self.assertIn("non recoñece (outro-programa)", str(erro.exception))
        self.assertEqual(self.chaveiro.chamadas, [])  # nin se consultou o chaveiro
        self._comprobar_sen_rexistro(antes)

    def test_liña_de_ordes_non_anonimiza_pero_converte_sen_anonimizar(self):
        self._crear_orixe()
        antes = _instantanea(self.orixe)
        self.chaveiro.almacen.clear()
        entrada = Path(self._tmp.name) / "inventado.txt"
        entrada.write_text("Texto inventado sen persoas.", encoding="utf-8")
        saida = io.StringIO()
        with mock.patch.object(cli_conversor.conversor, "converter") as converter, redirect_stdout(saida):
            self.assertEqual(cli_conversor.main([str(entrada), "--anonimizar"]), 1)
        converter.assert_not_called()
        self.assertIn("Non se puido copiar", saida.getvalue())
        self._comprobar_sen_rexistro(antes)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(cli_conversor.main([str(entrada), "--saida", str(Path(self._tmp.name) / "saida")]), 0)
        self.assertTrue((Path(self._tmp.name) / "saida" / "inventado.txt.md").exists())
        self._comprobar_sen_rexistro(antes)

    def test_pantalla_avisa_e_non_converte(self):
        self._crear_orixe()
        self.chaveiro.almacen.clear()
        entrada = Path(self._tmp.name) / "inventado.txt"
        entrada.write_text("Texto inventado.", encoding="utf-8")
        eventos = []
        api = pantalla_conversor.Api(emitir=lambda e, d: eventos.append((e, d)))
        with mock.patch.object(pantalla_conversor.conversor, "converter") as converter:
            api.converter({"rutas": [str(entrada)], "anonimizar": True, "modo": "automatico"})
            api._fio.join(30)
        converter.assert_not_called()
        evento, datos = eventos[-1]
        self.assertEqual(evento, "erro")
        self.assertTrue(datos["mensaxe"].startswith("Non se puido copiar"))
        self.assertIsNone(datos["aviso_rexistro"])
        self.assertFalse(self.destino.exists() and any(self.destino.iterdir()))


class TestDuasAperturasAVez(_Base):
    def test_dous_fios(self):
        self._crear_orixe()
        barreira = threading.Barrier(2)
        resultados, erros = [], []

        def abrir():
            try:
                barreira.wait(5)
                resultados.append(rexistro_reductor.abrir())
            except Exception as e:  # noqa: BLE001
                erros.append(e)

        fios = [threading.Thread(target=abrir) for _ in range(2)]
        for f in fios:
            f.start()
        for f in fios:
            f.join(30)
        self.assertEqual(erros, [])
        self.assertEqual(sum(1 for _, aviso in resultados if aviso), 1)
        for rexistro, _ in resultados:
            self.assertEqual(rexistro.reverter("PERSOA_000001", "proba", _CONTRASINAL)["nomes"], [_PERSOAS[0][0]])
        # Sen códigos repetidos entre as dúas instancias.
        (r1, _), (r2, _) = resultados
        c1, *_ = r1.resolver_ou_crear(Grupo(representante="Primeira Nova Inventada"))
        c2, *_ = r2.resolver_ou_crear(Grupo(representante="Segunda Nova Inventada"))
        self.assertEqual({c1, c2}, {"PERSOA_500001", "PERSOA_500002"})
        self._sen_provisionais()

    def test_dous_procesos(self):
        """Dous procesos (dúas xanelas ou xanela e liña de ordes) abren á vez
        un rexistro sen migrar: unha copia, un aviso e ningún erro."""
        self._crear_orixe(usar_chaveiro=False)  # clave en ficheiro: o chaveiro falso non pasa a outro proceso
        antes = _instantanea(self.orixe)
        sinal = Path(self._tmp.name) / "comezar"
        script = (
            "import sys, time\n"
            "from pathlib import Path\n"
            "from anonimizador import arranque_conversor, rexistro_reductor\n"
            "arranque_conversor.cartafol_documentos = lambda: Path(sys.argv[1])\n"
            "while not Path(sys.argv[2]).exists(): time.sleep(0.01)\n"
            "rexistro, aviso = rexistro_reductor.abrir(usar_chaveiro=False)\n"
            "print('COPIADO' if aviso else 'XA_ESTABA')\n"
            "print(rexistro.reverter('PERSOA_000001', 'proba', sys.argv[3])['nomes'][0])\n"
        )
        entorno = {**os.environ, "PYTHONPATH": str(RAIZ / "src"), "ANONIMIZADOR_IDIOMA": "gl",
                   "PYTHON_KEYRING_BACKEND": "keyring.backends.fail.Keyring"}
        procesos = [subprocess.Popen([sys.executable, "-c", script, str(self.documentos), str(sinal), _CONTRASINAL],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=entorno, text=True)
                    for _ in range(2)]
        time.sleep(1.5)  # que os dous estean agardando
        sinal.touch()
        saidas = [p.communicate(timeout=120) for p in procesos]
        for p, (out, err) in zip(procesos, saidas):
            self.assertEqual(p.returncode, 0, err)
        liñas = sorted(out.split("\n")[0] for out, _ in saidas)
        self.assertEqual(liñas, ["COPIADO", "XA_ESTABA"])
        for out, _ in saidas:
            self.assertEqual(out.split("\n")[1], _PERSOAS[0][0])
        self.assertEqual(_instantanea(self.orixe), antes)
        self._sen_provisionais()


class TestNumeracion(_Base):
    def test_sen_choques_entre_o_orixinal_e_a_copia(self):
        codigos = self._crear_orixe()
        reductor, _ = rexistro_reductor.abrir()
        anonimizador = RexistroCorrespondencias(self.orixe)  # o outro programa, co seu rexistro
        novo_reductor, *_ = reductor.resolver_ou_crear(Grupo(representante="Nova No Reductor"))
        novo_anon, *_ = anonimizador.resolver_ou_crear(Grupo(representante="Nova No Anonimizador"))
        self.assertEqual(novo_reductor, "PERSOA_500001")
        self.assertEqual(novo_anon, "PERSOA_000004")
        # Os códigos anteriores á copia son as mesmas persoas nos dous; os novos non coinciden.
        for nome, _ in _PERSOAS:
            self.assertEqual(reductor.reverter(codigos[nome], "proba", _CONTRASINAL)["nomes"],
                             anonimizador.reverter(codigos[nome], "proba", _CONTRASINAL)["nomes"])
        with self.assertRaises(KeyError):
            anonimizador.reverter(novo_reductor, "proba", _CONTRASINAL)
        with self.assertRaises(KeyError):
            reductor.reverter(novo_anon, "proba", _CONTRASINAL)
        # Unha persoa xa coñecida (por DNI) conserva o seu código no Reductor.
        codigo, *_ = reductor.resolver_ou_crear(Grupo(representante="X. Inventado Pereira", dni=_PERSOAS[0][1]))
        self.assertEqual(codigo, codigos[_PERSOAS[0][0]])

    def test_un_rexistro_novo_tamen_comeza_en_500001_e_segue_contando(self):
        reductor, _ = rexistro_reductor.abrir()
        c1, *_ = reductor.resolver_ou_crear(Grupo(representante="Primeira Inventada"))
        c2, *_ = rexistro_reductor.abrir()[0].resolver_ou_crear(Grupo(representante="Segunda Inventada"))
        self.assertEqual((c1, c2), ("PERSOA_500001", "PERSOA_500002"))

    def test_un_rexistro_escollido_tamen_numera_desde_500001(self):
        reductor, _ = rexistro_reductor.abrir(Path(self._tmp.name) / "escollido", usar_chaveiro=False)
        codigo, *_ = reductor.resolver_ou_crear(Grupo(representante="Persoa Inventada"))
        self.assertEqual(codigo, "PERSOA_500001")


class TestPreferencias(_Base):
    """Ao arrancar a 1.4.0 por primeira vez, o idioma e o modo anonimizado da
    1.3.0 (no `preferencias.json` compartido) pásanse ao cartafol propio."""

    def setUp(self):
        super().setUp()
        self.vello = self.documentos / "Anonimizador" / "preferencias.json"
        self.vello.parent.mkdir()
        self.vello.write_text('{"idioma": "es", "conversor_modo_anonimizado": "automatico", '
                              '"copia_md": true, "outra": "do outro programa"}', encoding="utf-8")
        self.novo = self.documentos / "Reductor de tokens"
        self.novo.mkdir()

    def test_copia_so_o_idioma_e_o_modo(self):
        import json
        antes = self.vello.read_bytes()
        self.assertTrue(rexistro_reductor.copiar_preferencias(self.novo))
        self.assertEqual(json.loads((self.novo / "preferencias.json").read_text(encoding="utf-8")),
                         {"idioma": "es", "conversor_modo_anonimizado": "automatico"})
        self.assertEqual(self.vello.read_bytes(), antes)
        self.assertEqual(rexistro_reductor._PREFERENCIAS_COPIADAS[1], pantalla_conversor.PREFERENCIA_MODO)

    def test_non_substitúe_as_propias(self):
        (self.novo / "preferencias.json").write_text('{"idioma": "gl"}', encoding="utf-8")
        self.assertFalse(rexistro_reductor.copiar_preferencias(self.novo))
        self.assertEqual((self.novo / "preferencias.json").read_text(encoding="utf-8"), '{"idioma": "gl"}')

    def test_un_ficheiro_vello_estragado_non_impide_arrancar(self):
        for contido in ("{non é json", "[1, 2]", '{"copia_md": true}'):
            with self.subTest(contido=contido):
                self.vello.write_text(contido, encoding="utf-8")
                self.assertFalse(rexistro_reductor.copiar_preferencias(self.novo))
                self.assertFalse((self.novo / "preferencias.json").exists())

    def test_sen_ficheiro_vello(self):
        self.vello.unlink()
        self.assertFalse(rexistro_reductor.copiar_preferencias(self.novo))

    def test_o_arranque_da_store_e_a_pantalla_abren_co_idioma_de_antes(self):
        for entrada in (arranque_conversor.main, pantalla_conversor.main):
            with self.subTest(entrada=entrada.__module__):
                (self.novo / "preferencias.json").unlink(missing_ok=True)
                cwd = os.getcwd()
                visto = []
                try:
                    with mock.patch.dict(os.environ), \
                            mock.patch.object(arranque_conversor, "raiz_instalacion",
                                              return_value=Path(self._tmp.name) / "paquete"), \
                            mock.patch.object(pantalla_conversor, "executar",
                                              side_effect=lambda: visto.append(pantalla_conversor.idioma.actual())):
                        os.environ.pop("ANONIMIZADOR_IDIOMA", None)
                        entrada()
                finally:
                    os.chdir(cwd)
                self.assertEqual(visto, ["es"])


class TestServizoNoMotor(_Base):
    def test_servizo_descoñecido_non_se_abre_nin_consulta_o_chaveiro(self):
        RexistroCorrespondencias(self.destino, usar_chaveiro=True, servizo_chaveiro="reductor-de-tokens")
        marcador = self.destino / "clave.chaveiro"
        marcador.write_text(marcador.read_text(encoding="utf-8").replace("reductor-de-tokens", "chaveiro-alleo"),
                            encoding="utf-8")
        self.chaveiro.chamadas.clear()
        with self.assertRaises(RuntimeError) as erro:
            RexistroCorrespondencias(self.destino)
        self.assertIn("chaveiro-alleo", str(erro.exception))
        self.assertEqual(self.chaveiro.chamadas, [])

    def test_non_se_crea_cun_servizo_fora_da_lista(self):
        with self.assertRaises(ValueError):
            RexistroCorrespondencias(self.destino, servizo_chaveiro="outro")

    def test_mensaxe_traducida(self):
        from anonimizador import idioma
        marcador = Path(self._tmp.name) / "clave.chaveiro"
        marcador.write_text("Identificador: x\nServizo: alleo\n", encoding="utf-8")
        with self.assertRaises(RuntimeError) as erro:
            registry_mod.ler_marcador_chaveiro(marcador)
        self.assertEqual(idioma.traducir_mensaxe(str(erro.exception), "es"),
                         "este registro guarda su clave en un servicio del llavero que este programa no reconoce "
                         "(alleo); por seguridad no se abre")


if __name__ == "__main__":
    unittest.main()
