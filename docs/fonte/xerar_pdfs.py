#!/usr/bin/env python3
"""Xera os PDF do manual a partir dos HTML de docs/fonte/.

    python3 docs/fonte/xerar_pdfs.py            # os tres
    python3 docs/fonte/xerar_pdfs.py 10es       # só un (10, 10es, 10en)

Imprime cada HTML a PDF con Chrome/Chromium en modo headless. Non precisa
instalar nada: só un Chrome, Chromium ou Edge. Ruta propia: variable de
contorno CHROME.

  10-manual-do-conversor.html      -> docs/10-Manual-do-conversor.pdf
  10-manual-del-conversor.es.html  -> docs/es/10-Manual-del-conversor.pdf
  10-user-manual.en.html           -> docs/en/10-User-manual.pdf

As imaxes están en docs/fonte/img/; as capturas fanse con
docs/fonte/capturar_pantallas_conversor.py (datos inventados).
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

FONTE = Path(__file__).resolve().parent
RAIZ = FONTE.parents[1]

DOCUMENTOS = {
    "10": ("10-manual-do-conversor.html", RAIZ / "docs" / "10-Manual-do-conversor.pdf"),
    "10es": ("10-manual-del-conversor.es.html", RAIZ / "docs" / "es" / "10-Manual-del-conversor.pdf"),
    "10en": ("10-user-manual.en.html", RAIZ / "docs" / "en" / "10-User-manual.pdf"),
}

CANDIDATOS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def buscar_chrome() -> str:
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    for c in CANDIDATOS:
        if os.path.isabs(c) and os.path.exists(c):
            return c
        if not os.path.isabs(c) and shutil.which(c):
            return shutil.which(c)
    sys.exit("Non se atopou Chrome/Chromium/Edge. Indica a ruta coa variable CHROME.")


def imprimir(chrome: str, html: Path, saida: Path) -> None:
    saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.exists():
        saida.unlink()
    with tempfile.TemporaryDirectory() as perfil:  # perfil novo: nada de cachés nin extensións
        cmd = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", f"--user-data-dir={perfil}",
               "--no-pdf-header-footer", f"--print-to-pdf={saida}", html.as_uri()]
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        # Algunhas versións de Chrome escriben o PDF pero non rematan o proceso:
        # agárdase a que o ficheiro exista e deixe de medrar, e entón péchase.
        tamano, estable, inicio = -1, 0, time.time()
        while time.time() - inicio < 180:
            if saida.exists():
                actual = saida.stat().st_size
                estable = estable + 1 if actual == tamano and actual > 0 else 0
                tamano = actual
                if estable >= 4:
                    break
            elif proc.poll() is not None:
                break
            time.sleep(0.5)
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(10)
            except subprocess.TimeoutExpired:
                proc.kill()
    if not saida.exists() or saida.stat().st_size == 0:
        sys.exit(f"Non se puido xerar {saida}")
    print(f"xerado: {os.path.relpath(saida, RAIZ)} ({saida.stat().st_size // 1024} KB)")


def main() -> None:
    escollidos = sys.argv[1:] or list(DOCUMENTOS)
    chrome = buscar_chrome()
    for clave in escollidos:
        if clave not in DOCUMENTOS:
            sys.exit(f"Documento descoñecido: {clave} (opcións: {', '.join(DOCUMENTOS)})")
        html, saida = DOCUMENTOS[clave]
        imprimir(chrome, FONTE / html, saida)


if __name__ == "__main__":
    main()
