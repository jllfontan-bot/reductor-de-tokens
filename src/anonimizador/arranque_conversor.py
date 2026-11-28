"""Arranque do Reductor de tokens instalado dende a Microsoft
Store (paquete MSIX).

O manifesto do paquete lanza `runtime\\python\\pythonw.exe -m
anonimizador.arranque_conversor` (ver `instalador/msix/`):

- Tesseract (OCR): `TESSDATA_PREFIX` e `PATH` só para este proceso.
- Cartafol de traballo en `Documentos\\Reductor de tokens`: alí viven o
  rexistro cifrado e `preferencias.json`. NON en `%LOCALAPPDATA%`: nun MSIX Windows
  desvía esas escrituras a un cartafol privado do paquete e bórrao ao
  desinstalar, e sen o rexistro xa non se pode saber quen é cada PERSOA_.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# INVARIANTE: o rexistro cifrado vive en Documentos\Reductor de tokens\datos_rexistro desde a 1.4.0. Ata a
# 1.3.0 compartíase en Documentos\Anonimizador; a primeira vez cópiase de alí (`rexistro_reductor`: copia, nunca
# move, e avisa). Movelo sen migración fai que as persoas reciban outros códigos.
NOME_CARTAFOL = "Reductor de tokens"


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


def main() -> None:
    preparar_entorno(raiz_instalacion())
    datos = cartafol_documentos() / NOME_CARTAFOL
    datos.mkdir(parents=True, exist_ok=True)
    from .rexistro_reductor import copiar_preferencias

    copiar_preferencias(datos)  # idioma e modo da 1.3.0, a primeira vez
    os.chdir(datos)
    from .pantalla_conversor import executar

    executar()


if __name__ == "__main__":
    main()
