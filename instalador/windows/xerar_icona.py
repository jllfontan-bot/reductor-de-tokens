#!/usr/bin/env python3
"""Xera `asistente-conversor.bmp` (imaxe lateral do asistente do instalador clásico) co
logo de Reductor de tokens: o pórtico en branco sobre a súa cor.

Uso (nun contorno con Pillow):
    python3 instalador/windows/xerar_icona.py

O `.bmp` e o `conversor.ico` VERSIÓNANSE xunto a este script. O `.ico` e as
imaxes de `instalador/msix/logo/` non se debuxan aquí: son as do logo
aprobado, xeradas fóra do repositorio.
"""

from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
COR = (75, 42, 107)


def bitmap_asistente(logo: Image.Image) -> Image.Image:
    """164x314, o tamaño que espera MUI2 para as páxinas de benvida/final."""
    bm = Image.new("RGB", (164, 314), COR)
    ic = logo.convert("RGBA").resize((148, 148), Image.LANCZOS)
    bm.paste(ic, (8, 24), ic)
    return bm


if __name__ == "__main__":
    saida = AQUI / "asistente-conversor.bmp"
    bitmap_asistente(Image.open(AQUI.parent / "msix" / "logo" / "logo_nombre_256.png")).save(saida, format="BMP")
    print("Xerado", saida)
