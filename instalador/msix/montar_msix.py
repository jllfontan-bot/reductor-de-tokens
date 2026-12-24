#!/usr/bin/env python3
"""Monta o cartafol do paquete MSIX do Reductor de tokens a partir do árbore
de Windows que xa xera `crear-paquetes.sh` (build/staging-windows).

Uso: montar_msix.py <staging-windows> <destino>

O destino queda listo para `makeappx pack /d <destino>` (iso faise en
Windows, ver .github/workflows/msix.yml):
- todo o árbore menos o lanzador .vbs do instalador clásico;
- `anonimizador.pth` en site-packages, para que `python -m
  anonimizador.arranque_conversor` atope o código (ruta relativa: o paquete
  instálase onde Windows queira);
- o manual en docs/ (`pantalla_conversor.MANUAL`);
- AppxManifest.xml (de `AppxManifest-conversor.xml`) coa versión do ficheiro
  VERSION (a.b.c -> a.b.c.0: a Store esixe o cuarto número a 0) e as iconas
  en Assets/.

As iconas son as de instalador/msix/logo/.
"""
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
MANIFESTO = AQUI / "AppxManifest-conversor.xml"
_LOGO = AQUI / "logo"  # imaxes aprobadas (pórtico en branco, co nome)
_ICONAS = ("Square44x44Logo.png", "Square150x150Logo.png", "StoreLogo.png", "Wide310x150Logo.png")
# - o lanzador do instalador clásico;
# - a plantilla DESEMPAQUETADA de python-docx (leva un `[Content_Types].xml`,
#   nome reservado do propio formato do paquete: makeappx fallaba con
#   0x8007007b). En execución python-docx só usa `templates/default.docx`.
_SEN_EMPAQUETAR = {"Iniciar-Conversor.vbs", "default-docx-template"}
# Nomes que usa o propio formato do paquete (OPC/MSIX)
_NOMES_DO_PAQUETE = {"[content_types].xml", "appxblockmap.xml", "appxsignature.p7x", "appxmetadata"}
# Van canda python.exe (`crear-paquetes.sh`): o Python portátil non trae a primeira.
_DLL_VISUAL_C = ("msvcp140.dll", "vcruntime140.dll", "vcruntime140_1.dll")
# relativo a runtime\python\Lib\site-packages
_PTH = "..\\..\\..\\..\\anonimizador-xuridico\\src\n"


def version_msix() -> str:
    partes = (RAIZ / "VERSION").read_text(encoding="utf-8").strip().split(".")
    if len(partes) != 3 or not all(p.isdigit() and int(p) <= 65535 for p in partes):
        raise SystemExit(f"VERSION ten que ser a.b.c (números <= 65535), non {partes!r}")
    return ".".join(partes) + ".0"


_RESERVADOS = {"con", "prn", "aux", "nul", *(f"com{i}" for i in range(10)), *(f"lpt{i}" for i in range(10))}
_PROHIBIDOS = set('<>:"|?*%') | {chr(i) for i in range(32)}


def nomes_invalidos(cartafol: Path) -> list[str]:
    """Rutas que Windows/makeappx non aceptan (makeappx só di 0x8007007b,
    sen dicir cal): nomes de dispositivo (CON, AUX... tamén con extensión),
    caracteres prohibidos, remate en punto ou espazo, ou rutas longas."""
    malos = []
    for ruta in cartafol.rglob("*"):
        rel = ruta.relative_to(cartafol)
        for parte in rel.parts:
            if (parte.split(".")[0].lower() in _RESERVADOS or set(parte) & _PROHIBIDOS
                    or (parte.lower() in _NOMES_DO_PAQUETE and rel != Path("AppxManifest.xml"))
                    or parte.endswith((".", " ")) or len(parte) > 255):
                malos.append(str(rel))
                break
        else:
            if len(str(rel)) > 200:
                malos.append(f"{rel} (ruta de {len(str(rel))} caracteres)")
    return malos


def iconas(assets: Path) -> None:
    assets.mkdir(parents=True, exist_ok=True)
    for nome in _ICONAS:
        shutil.copyfile(_LOGO / nome, assets / nome)


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    staging, destino = Path(sys.argv[1]), Path(sys.argv[2])
    if not (staging / "runtime" / "python" / "pythonw.exe").is_file():
        raise SystemExit(f"{staging} non parece o árbore de Windows (falta runtime/python/pythonw.exe)")
    for dll in _DLL_VISUAL_C:
        if not (staging / "runtime" / "python" / dll).is_file():
            raise SystemExit(f"Falta runtime/python/{dll}: sen o Visual C++ instalado, o programa non arrincaría")
    shutil.rmtree(destino, ignore_errors=True)
    shutil.copytree(staging, destino, ignore=lambda d, nomes: [n for n in nomes if n in _SEN_EMPAQUETAR])
    (destino / "runtime" / "python" / "Lib" / "site-packages" / "anonimizador.pth").write_text(_PTH, encoding="ascii")
    version = version_msix()
    manifesto = MANIFESTO.read_text(encoding="utf-8").replace("{VERSION}", version)
    (destino / "AppxManifest.xml").write_text(manifesto, encoding="utf-8")
    iconas(destino / "Assets")
    for pdf in [*(RAIZ / "docs").glob("10-*.pdf"), *(RAIZ / "docs" / "es").glob("10-*.pdf"),
                *(RAIZ / "docs" / "en").glob("10-*.pdf")]:
        copia = destino / "docs" / pdf.relative_to(RAIZ / "docs")
        copia.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pdf, copia)
    malos = nomes_invalidos(destino)
    if malos:
        raise SystemExit("Nomes que non admite un MSIX:\n  " + "\n  ".join(malos))
    print(f"Paquete montado en {destino} (versión {version})")


if __name__ == "__main__":
    main()
