# Reductor de tokens

Converte documentos a Markdown (`.md`), no propio equipo, para gastar menos tokens ao usalos cunha intelixencia
artificial. Opcionalmente anonimízaos antes. O programa non envía nada fóra do equipo nin abre ningún porto.

Está na Microsoft Store (Store ID `9NMM4DRL6FCC`). As versións ata a 1.3.0 saen doutro repositorio; a **1.4.0**,
a primeira deste, aínda non está publicada.

## Que converte

| Entrada | Sen anonimizar | Anonimizando |
|---|---|---|
| `.pdf`, `.docx`, `.odt`, `.txt`, `.md` e imaxes (con OCR) | si | si |
| Follas de cálculo: `.xlsx`, `.ods`, `.csv` | si | si |
| Presentacións, páxinas web e correos: `.pptx`, `.odp`, `.html`, `.htm`, `.eml` | si | non (aínda sen probas de fugas) |

Tamén admite cartafoles e `.zip`. O documento orixinal nunca se modifica.

A detección de datos persoais é automática e **non garante atopalos todos**: un `.md` anonimizado hai que revisalo
antes de compartilo.

## Rexistro de correspondencias

Só ao anonimizar. Está cifrado en `Documentos\Reductor de tokens\datos_rexistro`, coa clave no chaveiro do sistema
(no Administrador de credenciais de Windows, servizo `reductor-de-tokens`). As persoas novas numéranse desde
`PERSOA_500001`.

Quen usou a 1.3.0 ou anterior ten o seu rexistro en `Documentos\Anonimizador`: a primeira vez que anonimiza,
**cópiase** (non se move nin se borra) e o programa avísao. Detalle en [`docs/TECNICO.gl.md`](docs/TECNICO.gl.md).

## Executar desde o código

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download es_core_news_md
```

O OCR precisa ademais o programa Tesseract cos idiomas `spa`, `glg` e `eng`.

Pantalla:

```bash
PYTHONPATH=src python3 -m anonimizador.pantalla_conversor
```

Liña de ordes (sen `--anonimizar` non carga o modelo de linguaxe; con el, a anonimización é automática, sen
revisión):

```bash
PYTHONPATH=src python3 -m anonimizador.cli_conversor ejemplos/declaracion.txt --saida /tmp/saida
```

## Probas

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```

## Paquetes e documentación

- Empaquetado (Store, instalador de Windows e de Mac): [`instalador/README.md`](instalador/README.md).
- Manual: [galego](docs/10-Manual-do-conversor.pdf) · [castelán](docs/es/10-Manual-del-conversor.pdf).
- Ficha, política de privacidade e condicións de uso: `docs/store/` (as da 1.4.0 son un **borrador** pendente de
  valoración xurídica).
- Documentación técnica: [`docs/TECNICO.gl.md`](docs/TECNICO.gl.md). Procedencia do motor: [`MOTOR.md`](MOTOR.md).

## Licenza

Copyright © 2026 José Luis López Fontán.
Licenza cedida conforme á [EUPL v1.2](LICENCIA-EUPL-1.2.txt) ou, á escolla do licenciatario, á
[GNU AGPL v3](LICENSE). Compoñentes de terceiros: [`AVISOS-TERCEIROS.md`](AVISOS-TERCEIROS.md).
