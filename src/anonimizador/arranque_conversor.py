"""Arranque do Reductor de tokens instalado dende a Microsoft
Store (paquete MSIX).

O manifesto do paquete lanza `runtime\\python\\pythonw.exe -m
anonimizador.arranque_conversor` (ver `instalador/msix/`):

- Tesseract (OCR): `TESSDATA_PREFIX` e `PATH` só para este proceso.
- Cartafol de traballo en `Documentos\\Anonimizador`: alí viven o rexistro
  cifrado e `preferencias.json`. NON en `%LOCALAPPDATA%`: nun MSIX Windows
  desvía esas escrituras a un cartafol privado do paquete e bórrao ao
  desinstalar, e sen o rexistro xa non se pode saber quen é cada PERSOA_.
"""

from __future__ import annotations

import contextlib
import faulthandler
import os
import sys
from datetime import datetime
from pathlib import Path

# INVARIANTE: o rexistro cifrado vive en Documentos\Anonimizador\datos_rexistro, onde o deixaron as versións
# anteriores. Movelo sen migración (que copie, nunca mova, e avise) fai que as persoas reciban outros códigos.
# Compártese co anonimizador (D6: unha persoa recibe o mesmo código nos dous programas; «Contrato do rexistro»
# en MOTOR.md).
NOME_CARTAFOL = "Anonimizador"


def raiz_instalacion() -> Path:
    """Cartafol do paquete: `runtime\\python\\pythonw.exe` -> raíz."""
    return Path(sys.executable).resolve().parents[2]


def cartafol_documentos() -> Path:
    """Documentos do usuario tal como os ve o Explorador (inclúe a
    redirección a OneDrive ou a outra unidade, que `~/Documents` non ve)."""
    if sys.platform == "win32":
        try:
            import ctypes
            from ctypes import wintypes
            import uuid

            folderid_documents = uuid.UUID("{FDD39AD0-238F-46AF-ADB4-6C85480369C7}")
            guid = (ctypes.c_byte * 16).from_buffer_copy(folderid_documents.bytes_le)
            ruta = ctypes.c_wchar_p()
            shell32 = ctypes.windll.shell32
            shell32.SHGetKnownFolderPath.argtypes = [ctypes.c_void_p, wintypes.DWORD, wintypes.HANDLE,
                                                     ctypes.POINTER(ctypes.c_wchar_p)]
            if shell32.SHGetKnownFolderPath(ctypes.byref(guid), 0, None, ctypes.byref(ruta)) == 0:
                try:
                    return Path(ruta.value)
                finally:
                    ctypes.windll.ole32.CoTaskMemFree(ruta)
        except Exception as e:  # nunca deixar o programa sen arrincar por isto
            print(f"Non se puido ler o cartafol Documentos: {e!r}")
    return Path.home() / "Documents"


def preparar_entorno(raiz: Path) -> None:
    tesseract = raiz / "runtime" / "tesseract"
    os.environ["TESSDATA_PREFIX"] = str(tesseract / "tessdata")
    os.environ["PATH"] = str(tesseract / "bin") + os.pathsep + os.environ.get("PATH", "")


_TAMANO_MAXIMO_PECHES = 1_000_000  # bytes; pasado isto, empézase de novo


@contextlib.contextmanager
def rexistro_de_peches(cartafol: Path):
    """Se o programa cae (fallo de segmento dunha biblioteca), Python non chega
    a dicir nada: `faulthandler` deixa en `reductor-peches.log` por onde ía
    cada fío. Só puntos do código, sen datos nin nomes dos documentos. En
    Windows pode anotar tamén fallos que .NET (a xanela) resolve só: conta coma
    peche se a ese arranque lle falta a liña «saída normal». Só sen consola
    (`pythonw.exe`); hai que chamalo antes de `import webview`, que cambia o
    `sys.stderr` baleiro por `os.devnull`."""
    ficheiro = None
    if sys.stderr is None:
        ruta = cartafol / "reductor-peches.log"
        try:
            cheo = ruta.exists() and ruta.stat().st_size > _TAMANO_MAXIMO_PECHES
            ficheiro = open(ruta, "w" if cheo else "a", encoding="utf-8", buffering=1)
            ficheiro.write(f"--- arranque {datetime.now().isoformat(timespec='seconds')} ---\n")
            faulthandler.enable(file=ficheiro)
        except (OSError, ValueError, RuntimeError):  # sen isto o programa funciona igual
            ficheiro = None

    def anotar(liña: str) -> None:
        if ficheiro is not None:
            with contextlib.suppress(OSError, ValueError):
                ficheiro.write(f"--- {liña} ---\n")

    try:
        yield
    except Exception as e:
        from . import diagnostico

        anotar("erro: " + diagnostico.fallo(e))
        raise
    anotar("saída normal")  # o ficheiro queda aberto: `faulthandler` úsao ata o final do proceso


def main() -> None:
    preparar_entorno(raiz_instalacion())
    datos = cartafol_documentos() / NOME_CARTAFOL
    datos.mkdir(parents=True, exist_ok=True)
    os.chdir(datos)
    with rexistro_de_peches(datos):
        from .pantalla_conversor import executar

        executar()


if __name__ == "__main__":
    main()
