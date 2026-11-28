# Reductor de tokens

Converte documentos a Markdown, no propio equipo, para gastar menos tokens ao usalos cunha intelixencia
artificial. Opcionalmente anonimízaos antes. O programa non envía nada fóra do equipo.

> **README provisional.** O repositorio está a prepararse: o empaquetado (`instalador/`, o fluxo MSIX),
> `docs/TECNICO.gl.md`, `AVISOS-TERCEIROS.md` e os textos da Store aínda non están adaptados e non se debe
> distribuír ningún paquete saído de aquí.

O motor é unha copia do do Anonimizador xurídico: ver [`MOTOR.md`](MOTOR.md).

## Probas

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```

Precisa as dependencias de `requirements.txt`, o modelo `es_core_news_md` de spaCy e Tesseract.

## Licenza

Copyright © 2026 José Luis López Fontán.
Licenza cedida conforme á [EUPL v1.2](LICENCIA-EUPL-1.2.txt) ou, á escolla do licenciatario, á
[GNU AGPL v3](LICENSE). Compoñentes de terceiros: [`AVISOS-TERCEIROS.md`](AVISOS-TERCEIROS.md).
