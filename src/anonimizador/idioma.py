"""Idioma do programa: inglés (por defecto), castelán ou galego.

Decide tres cousas: os textos da interface (`t`), o prefixo dos códigos de
persoa que se escriben nos documentos (`PERSONA_000001` / `PERSOA_000001`) e
as etiquetas dos datos redactados (`[DIRECCIÓN]` / `[ENDEREZO]`).

Por dentro o código dunha persoa é SEMPRE `PERSOA_nnnnnn` (o rexistro
cifrado garda ese, e os documentos xa entregados lévano): `codigo_visible`
tradúceo ao saír cara a un documento ou á pantalla, e `codigo_canonico` volve
a el ao entrar (reversión, decisións de revisión). Así un documento
anonimizado en calquera dos dous idiomas -- ou cos antigos `ID_nnnnnn` --
pódese reverter igual.

Orde para saber o idioma: variable de contorno `ANONIMIZADOR_IDIOMA` (para
probas e scripts), despois a preferencia gardada pola pantalla de inicio
(`preferencias.json` no cartafol de traballo, xunto a `datos_rexistro`).
Se non hai ningunha:
  1. quen xa usaba o programa (hai `datos_rexistro` no cartafol de traballo e
     aínda non se decidiu o idioma) mantén o idioma co que viña funcionando
     (castelán: era o único por defecto; o galego xa o gardara quen o
     escolleu) e gárdase, aínda que o sistema estea noutro idioma;
  2. se non, o idioma do sistema (es -> es, gl -> gl, calquera outro -> en).
Unha instalación nova marca `idioma_auto` en `preferencias.json` para que o
rexistro que se cree despois non a faga pasar por «usuario antigo».
"""

from __future__ import annotations

import json
import locale
import os
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

IDIOMAS = {"en": "English", "es": "Castellano", "gl": "Galego"}
POR_DEFECTO = "en"
VARIABLE = "ANONIMIZADOR_IDIOMA"
FICHEIRO_PREFERENCIAS = "preferencias.json"

_DIR_TEXTOS = Path(__file__).resolve().parent / "textos"

# `en` usa o prefixo castelán: o motor só anonimiza castelán e galego.
_PREFIXO_PERSOA = {"en": "PERSONA", "es": "PERSONA", "gl": "PERSOA"}
_REXISTRO_PREVIO = "datos_rexistro"
_MARCA_AUTO = "idioma_auto"
# Idioma das versións sen inglés cando non se escollera ningún: castelán.
_IDIOMA_ANTIGO = "es"
_CODIGO_RE = re.compile(r"(?<![A-Za-z0-9_])(?:PERSOA|PERSONA|ID)_(\d{6})(?![0-9])")

# Etiqueta interna (a de `pipeline._ETIQUETA_REDACCION`) -> texto entre
# corchetes no documento. As que non cambian non fai falta poñelas.
_ETIQUETAS_ES = {
    "TELEFONO": "TELÉFONO",
    "MATRICULA": "MATRÍCULA",
    "ENDEREZO": "DIRECCIÓN",
    "COLEXIADO": "COLEGIADO",
    "DOCUMENTO_IDENTIDADE": "DOCUMENTO_IDENTIDAD",
    "TARXETA": "TARJETA",
    "SEGURIDADE_SOCIAL": "SEGURIDAD_SOCIAL",
}


def ficheiro_preferencias() -> Path:
    return Path.cwd() / FICHEIRO_PREFERENCIAS


def _ler_preferencias() -> dict:
    try:
        datos = json.loads(ficheiro_preferencias().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return datos if isinstance(datos, dict) else {}


# -- idioma do sistema ----------------------------------------------------------

_LANGID_PRIMARIO = {0x0A: "es", 0x56: "gl"}


def _normalizar(codigo: str) -> str:
    """`es_ES.UTF-8`, `gl-ES`, `en_US` -> `es`, `gl`, `en` ('' se non é nada)."""
    return re.split(r"[-_.@]", (codigo or "").strip().lower())[0]


def _idioma_windows() -> str:
    import ctypes
    langid = ctypes.windll.kernel32.GetUserDefaultUILanguage()
    if not langid:
        return ""
    # Cun idioma de interface coñecido que non é es/gl devólvese "en" (non "" para non
    # caer en `_idioma_locale`: un Windows en inglés con formato rexional español abriríase en español).
    return _LANGID_PRIMARIO.get(langid & 0x3FF, "en")


def _idioma_mac() -> str:
    saida = subprocess.run(["defaults", "read", "-g", "AppleLanguages"], capture_output=True,
                           text=True, timeout=5).stdout
    lingua = re.search(r'"?([A-Za-z]{2,3}(?:-[A-Za-z0-9]+)*)"?\s*[,)]', saida)
    return _normalizar(lingua.group(1)) if lingua else ""


def _idioma_locale() -> str:
    for variable in ("LANGUAGE", "LC_ALL", "LC_MESSAGES", "LANG"):
        valor = os.environ.get(variable, "").split(":")[0]
        if valor and valor not in ("C", "POSIX"):
            return _normalizar(valor)
    try:
        return _normalizar(locale.getlocale()[0] or "")
    except Exception:
        return ""


@lru_cache(maxsize=None)
def idioma_do_sistema() -> str:
    """Idioma do sistema reducido a un dos nosos: `es`, `gl` ou, para calquera
    outro (ou se non se pode saber), `en`. Nunca falla."""
    for detector in (_idioma_windows if sys.platform == "win32" else None,
                     _idioma_mac if sys.platform == "darwin" else None,
                     _idioma_locale):
        if detector is None:
            continue
        try:
            lingua = detector()
        except Exception:
            continue
        if lingua:
            return lingua if lingua in ("es", "gl") else "en"
    return POR_DEFECTO


def actual() -> str:
    """Idioma en uso agora mesmo ("en", "es" ou "gl")."""
    valor = os.environ.get(VARIABLE, "").strip().lower()
    if valor in IDIOMAS:
        return valor
    preferencias = _ler_preferencias()
    valor = preferencias.get("idioma")
    if valor in IDIOMAS:
        return valor
    if preferencias.get(_MARCA_AUTO):
        return idioma_do_sistema()
    # Primeira decisión nesta instalación: gárdase para non reabrila.
    try:
        if (Path.cwd() / _REXISTRO_PREVIO).exists():
            gardar_preferencia("idioma", _IDIOMA_ANTIGO)
            return _IDIOMA_ANTIGO
        gardar_preferencia(_MARCA_AUTO, True)
    except OSError:
        pass
    return idioma_do_sistema()


def ler_preferencia(clave: str, defecto=None):
    """Valor gardado dunha preferencia da pantalla de inicio (ex. `copia_md`)."""
    return _ler_preferencias().get(clave, defecto)


def gardar_preferencia(clave: str, valor) -> None:
    """Garda unha preferencia da pantalla de inicio no mesmo ficheiro có
    idioma (sobrevive a pechar o programa: a xanela de escritorio abre en
    modo privado e esquece o `localStorage`)."""
    datos = _ler_preferencias()
    datos[clave] = valor
    ruta = ficheiro_preferencias()
    temporal = ruta.with_suffix(".tmp")
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporal, ruta)


def gardar(idioma: str) -> None:
    """Garda a escolla da pantalla de inicio (sobrevive a pechar o programa)."""
    if idioma not in IDIOMAS:
        raise ValueError(f"idioma descoñecido: {idioma}")
    gardar_preferencia("idioma", idioma)


# -- textos -------------------------------------------------------------------

@lru_cache(maxsize=None)
def textos(idioma: str) -> dict:
    ruta = _DIR_TEXTOS / f"{idioma}.json"
    if idioma not in IDIOMAS or not ruta.is_file():
        return {}
    return json.loads(ruta.read_text(encoding="utf-8"))


def _respaldo(idioma: str) -> tuple:
    """Cadea de busca dun texto: idioma -> en -> es (sen repetir)."""
    return tuple(dict.fromkeys((idioma, "en", "es")))


def t(clave: str, idioma: str | None = None, **valores) -> str:
    """Texto `clave` no idioma pedido (ou no actual). Se faltase nese idioma
    úsase en e despois es antes ca amosar a clave: nunca un oco en branco."""
    idioma = idioma or actual()
    texto = next((x for x in (textos(i).get(clave) for i in _respaldo(idioma)) if x is not None), clave)
    return texto.format(**valores) if valores else texto


def textos_con_prefixo(prefixo: str, idioma: str | None = None) -> dict:
    """Todos os textos que comezan por `prefixo`, sen el (para o JavaScript
    dunha páxina: `const T = {...}`)."""
    idioma = idioma or actual()
    xuntos = {}
    for i in reversed(_respaldo(idioma)):
        xuntos.update(textos(i))
    return {c[len(prefixo):]: v for c, v in xuntos.items() if c.startswith(prefixo)}


@lru_cache(maxsize=None)
def _patrons_mensaxes() -> list:
    """Mensaxes en galego que chegan á pantalla desde módulos que non saben de
    idiomas (rexistro, explorador...): claves "msx.*", co texto galego exacto
    e {marcadores} para as partes variables."""
    patrons = []
    for clave, texto in textos("gl").items():
        if not clave.startswith("msx."):
            continue
        partes = re.split(r"\{(\w+)\}", texto)
        regex = "".join(re.escape(x) if i % 2 == 0 else f"(?P<{x}>.+?)" for i, x in enumerate(partes))
        patrons.append((re.compile(regex, re.S), clave))
    return patrons


def traducir_mensaxe(mensaxe: str, idioma: str | None = None) -> str:
    """Traduce unha mensaxe galega coñecida (ex. o texto dunha excepción do
    rexistro) ao idioma actual; a que non coñece devólvea tal cal."""
    idioma = idioma or actual()
    if idioma == "gl" or not mensaxe:
        return mensaxe
    limpa = mensaxe[1:-1] if len(mensaxe) > 1 and mensaxe[0] == mensaxe[-1] == "'" else mensaxe  # str(KeyError)
    for regex, clave in _patrons_mensaxes():
        m = regex.fullmatch(limpa)
        if m:
            return t(clave, idioma, **m.groupdict())
    return mensaxe


# -- códigos e etiquetas dos documentos ---------------------------------------

def e_codigo_persoa(texto: str) -> bool:
    return bool(_CODIGO_RE.fullmatch(texto or ""))


def codigo_canonico(codigo: str) -> str:
    """`PERSONA_000007` / `ID_000007` -> `PERSOA_000007` (o do rexistro)."""
    m = _CODIGO_RE.fullmatch(codigo or "")
    return f"PERSOA_{m.group(1)}" if m else codigo


def codigo_visible(codigo: str, idioma: str | None = None) -> str:
    """`PERSOA_000007` -> `PERSONA_000007` en castelán; o resto, igual."""
    m = _CODIGO_RE.fullmatch(codigo or "")
    if not m:
        return codigo
    prefixo = _PREFIXO_PERSOA.get(idioma or actual(), "PERSONA")
    return f"{prefixo}_{m.group(1)}"


def codigos_visibles_no_texto(texto: str, idioma: str | None = None) -> str:
    """Todos os códigos de persoa dun texto no prefixo do idioma."""
    prefixo = _PREFIXO_PERSOA.get(idioma or actual(), "PERSONA")
    return _CODIGO_RE.sub(lambda m: f"{prefixo}_{m.group(1)}", texto)


def etiqueta(interna: str, idioma: str | None = None) -> str:
    """Texto entre corchetes dun dato redactado (`ENDEREZO` -> `DIRECCIÓN`)."""
    if (idioma or actual()) in ("es", "en"):
        return _ETIQUETAS_ES.get(interna, interna)
    return interna
