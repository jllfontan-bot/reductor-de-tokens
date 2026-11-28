"""Rexistro de correspondencias propio do Reductor de tokens e migración
desde o rexistro que compartía co Anonimizador (fase B3, 28/11/2026).

Ata a 1.3.0 o Reductor usaba o rexistro de `Documentos\\Anonimizador\\
datos_rexistro` (servizo `anonimizador-xuridico` no chaveiro). Desde a 1.4.0
ten o seu en `Documentos\\Reductor de tokens\\datos_rexistro` (servizo
`reductor-de-tokens`).

Migración (só para o rexistro por defecto e só ao anonimizar, que é cando se
abre o rexistro): se aínda non hai rexistro propio e si o compartido, cópiase
baixo o bloqueo do orixinal (o mesmo que usan as instancias do outro
programa) a un cartafol provisional; compróbase que a copia é idéntica e que
`rexistro.enc` e a auditoría se descifran; gárdase a clave nunha entrada nova
do chaveiro (servizo `reductor-de-tokens`) e renoméase o cartafol provisional.
Despois avísase (pantalla e liña de ordes). NON se copia `sesions.enc`
(revisións pendentes do outro programa). Do orixinal NON se borra nin se
reescribe nada, tampouco a súa entrada do chaveiro: só se le (e úsase o seu
`rexistro.lock` para o bloqueo).

Se algo falla (clave non atopada, disco cheo...), `MigracionFallida`: NON se
crea un rexistro baleiro, que daría códigos novos a persoas xa coñecidas.
Converter sen anonimizar segue funcionando (non abre o rexistro).

As persoas novas do rexistro do Reductor (migrado ou novo) numéranse desde
`NUMERO_INICIAL` (decisión D4): tras a copia, os dous rexistros seguirían
contando desde o mesmo número e un mesmo `PERSOA_000050` sería persoas
distintas en cada programa.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import stat
import tempfile
from pathlib import Path

from . import arranque_conversor, idioma

SERVIZO_CHAVEIRO = "reductor-de-tokens"
NUMERO_INICIAL = 500_001
CARTAFOL_ANTIGO = "Anonimizador"  # o rexistro compartido ata a 1.3.0: NON cambiar (é a orixe da migración)
_COPIADOS = ("rexistro.enc", "auditoria.enc", "clave.key")  # nunca `sesions.enc` nin o marcador do orixinal
_DO_REXISTRO = ("rexistro.enc", "clave.key", "clave.chaveiro")


class MigracionFallida(RuntimeError):
    """Non se puido copiar o rexistro compartido: a mensaxe xa vai no idioma
    da interface e di que converter sen anonimizar segue funcionando."""


def rexistro_por_defecto() -> Path:
    """`Documentos\\Reductor de tokens\\datos_rexistro`."""
    return arranque_conversor.cartafol_documentos() / arranque_conversor.NOME_CARTAFOL / "datos_rexistro"


def rexistro_antigo() -> Path:
    """O rexistro compartido ata a 1.3.0: `Documentos\\Anonimizador\\datos_rexistro`."""
    return arranque_conversor.cartafol_documentos() / CARTAFOL_ANTIGO / "datos_rexistro"


def _ten_rexistro(cartafol: Path) -> bool:
    return any((cartafol / nome).exists() for nome in _DO_REXISTRO)


def _mesma_ruta(a: Path, b: Path) -> bool:
    return os.path.normcase(str(a.resolve())) == os.path.normcase(str(b.resolve()))


def abrir(cartafol: str | Path | None = None, usar_chaveiro: bool = True):
    """(rexistro, aviso): o rexistro do Reductor (por defecto, o propio) e o
    aviso de migración se acaba de copiarse o compartido (se non, `None`).
    `MigracionFallida` se había que copialo e non se puido."""
    from .registry import RexistroCorrespondencias

    defecto = rexistro_por_defecto()
    cartafol = Path(cartafol) if cartafol else defecto
    aviso = None
    orixe = None
    if not _ten_rexistro(cartafol) and _mesma_ruta(cartafol, defecto):
        orixe = rexistro_antigo()
        if (orixe / "rexistro.enc").exists():
            aviso = _migrar(orixe, cartafol, usar_chaveiro)
    rexistro = RexistroCorrespondencias(cartafol, usar_chaveiro=usar_chaveiro, servizo_chaveiro=SERVIZO_CHAVEIRO,
                                        numero_minimo=NUMERO_INICIAL)
    if aviso:
        with rexistro._bloqueo:
            rexistro._rexistrar_auditoria("copia_do_rexistro_compartido", "-", f"copiado de {orixe}")
    return rexistro, aviso


def _sha256(ruta: Path) -> str:
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def _migrar(orixe: Path, destino: Path, usar_chaveiro: bool) -> str | None:
    from . import registry

    destino.parent.mkdir(parents=True, exist_ok=True)
    # O bloqueo do ORIXINAL: mentres se copia, nin o outro programa nin outra
    # apertura do Reductor cambian o rexistro compartido (e dúas aperturas á
    # vez fan a copia unha soa vez).
    with registry._bloqueo_para(orixe):
        if _ten_rexistro(destino):
            return None  # outra apertura copiouno mentres se agardaba
        try:
            clave = registry.ler_clave_existente(orixe)
        except Exception as e:  # noqa: BLE001
            raise _fallo(orixe, e) from e
        provisional = Path(tempfile.mkdtemp(prefix="datos_rexistro.copiando-", dir=destino.parent))
        entrada_nova = None
        try:
            for nome in _COPIADOS:
                if (orixe / nome).exists():
                    shutil.copyfile(orixe / nome, provisional / nome)
                    os.chmod(provisional / nome, stat.S_IRUSR | stat.S_IWUSR)
                    if _sha256(provisional / nome) != _sha256(orixe / nome):
                        raise OSError(f"a copia de {nome} non é idéntica ao orixinal")
            _comprobar_descifrado(provisional, clave)
            if not (provisional / "clave.key").exists():
                identificador = str(destino.resolve())
                if usar_chaveiro and _gardar_no_chaveiro(registry, identificador, clave):
                    entrada_nova = identificador
                    (provisional / "clave.chaveiro").write_text(
                        registry.texto_marcador_chaveiro(identificador, SERVIZO_CHAVEIRO), encoding="utf-8")
                else:
                    # coma un rexistro novo sen chaveiro: clave nun ficheiro só para o usuario
                    (provisional / "clave.key").write_bytes(clave)
                    os.chmod(provisional / "clave.key", stat.S_IRUSR | stat.S_IWUSR)
            if destino.exists():
                # Cartafol sen rexistro (ex. un intento anterior que non chegou a
                # crear a clave): só pode quedar o seu ficheiro de bloqueo.
                (destino / "rexistro.lock").unlink(missing_ok=True)
                destino.rmdir()
            provisional.rename(destino)
        except Exception as e:  # noqa: BLE001
            shutil.rmtree(provisional, ignore_errors=True)
            if entrada_nova:
                try:
                    registry.keyring.delete_password(SERVIZO_CHAVEIRO, entrada_nova)
                except Exception:  # noqa: BLE001
                    pass
            raise _fallo(orixe, e) from e
    return idioma.t("conversor.rexistro_copiado", orixe=str(orixe), destino=str(destino),
                    codigo=idioma.codigo_visible(f"PERSOA_{NUMERO_INICIAL:06d}"))


def _comprobar_descifrado(cartafol: Path, clave: bytes) -> None:
    from cryptography.fernet import Fernet

    fernet = Fernet(clave)
    json.loads(fernet.decrypt((cartafol / "rexistro.enc").read_bytes()).decode("utf-8"))
    auditoria = cartafol / "auditoria.enc"
    if auditoria.exists():
        for liña in auditoria.read_bytes().splitlines():
            if liña.strip():
                fernet.decrypt(liña.strip())


def _gardar_no_chaveiro(registry, identificador: str, clave: bytes) -> bool:
    """Garda a clave na entrada nova e compróbaa lendo; sen chaveiro, `False`."""
    if not registry._KEYRING_DISPONIBLE:
        return False
    try:
        registry.keyring.set_password(SERVIZO_CHAVEIRO, identificador, clave.decode("ascii"))
        return registry.keyring.get_password(SERVIZO_CHAVEIRO, identificador) == clave.decode("ascii")
    except Exception:  # noqa: BLE001
        return False


# Preferencias do Reductor no `preferencias.json` compartido ata a 1.3.0 (o resto son do outro programa).
_PREFERENCIAS_COPIADAS = ("idioma", "conversor_modo_anonimizado")


def copiar_preferencias(cartafol_novo: Path) -> bool:
    """Ao arrancar, antes de ler o idioma: se o cartafol propio aínda non ten
    `preferencias.json` e o compartido si, copia del só o idioma e o modo
    anonimizado (o orixinal só se le). Nunca impide arrancar: calquera
    problema deixa as preferencias por defecto. Devolve se copiou."""
    destino = Path(cartafol_novo) / idioma.FICHEIRO_PREFERENCIAS
    orixe = arranque_conversor.cartafol_documentos() / CARTAFOL_ANTIGO / idioma.FICHEIRO_PREFERENCIAS
    try:
        if destino.exists() or not orixe.is_file():
            return False
        datos = json.loads(orixe.read_text(encoding="utf-8"))
        copia = {c: datos[c] for c in _PREFERENCIAS_COPIADAS if c in datos} if isinstance(datos, dict) else {}
        if not copia:
            return False
        temporal = destino.with_suffix(".tmp")
        temporal.write_text(json.dumps(copia, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(temporal, destino)
        return True
    except (OSError, ValueError):
        return False


def _fallo(orixe: Path, erro: Exception) -> MigracionFallida:
    motivo = idioma.traducir_mensaxe(str(erro) or type(erro).__name__)
    return MigracionFallida(idioma.t("conversor.rexistro_non_copiado", orixe=str(orixe), motivo=motivo))
