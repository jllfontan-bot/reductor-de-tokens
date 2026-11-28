# Reductor de tokens — documentación técnica (galego)

Programa de escritorio e liña de ordes que converte documentos a Markdown no propio equipo, con ou sen
anonimizalos. Nin o texto nin ningún outro dato sae a internet, e non abre ningún porto.

## Licenza

Copyright © 2026 José Luis López Fontán. **Dobre licenza**, á escolla de quen o recibe: EUPL v1.2
([`LICENCIA-EUPL-1.2.txt`](../LICENCIA-EUPL-1.2.txt)) ou GNU AGPL v3 ([`LICENSE`](../LICENSE)); SPDX
`EUPL-1.2 OR AGPL-3.0-only`. Os paquetes montados levan PyMuPDF (AGPL-3.0) e o modelo `es_core_news_md` (GPL-3.0),
así que o paquete completo distribúese coa AGPL-3.0. Compoñentes e datos de terceiros:
[`AVISOS-TERCEIROS.md`](../AVISOS-TERCEIROS.md). Desenvolvido coa axuda de Claude (Anthropic) a través de Claude
Code; o autor dirixiu, revisou e probou o traballo. Sen ningunha garantía.

## Pezas

O paquete de Python chámase `anonimizador` (`src/anonimizador/`). O motor é unha copia: orixe, lista de ficheiros e
cambios en [`MOTOR.md`](../MOTOR.md).

| Módulo | Que fai |
|---|---|
| `conversor.py` | Converte un ficheiro, un cartafol ou un `.zip`; nomes de saída, escritura e partes |
| `cli_conversor.py` | Liña de ordes |
| `pantalla_conversor.py`, `templates/conversor.html` | Pantalla (pywebview, sen servidor) e revisión |
| `arranque_conversor.py` | Arranque instalado: Tesseract e cartafol de traballo |
| `rexistro_reductor.py` | Rexistro propio, copia do compartido e das preferencias |
| `lectura.py`, `pdf.py`, `pdf_estrutura.py`, `imaxes.py` | Lectura de `.txt`, `.md`, `.docx`, `.odt`, `.pdf` e imaxes (OCR) |
| `formatos/` | Lectores de follas, presentacións, HTML e correo (só sen anonimizar; ver `formatos/ESCONDITES.md`) |
| `follas_anonimizadas.py` | Anonimización de `.csv`, `.xlsx` e `.ods` cela a cela |
| `markdown_ia.py`, `titulos_pdf.py`, `taboas_pdf.py`, `aforro_ia.py` | Xeración do Markdown, títulos, táboas e aforro de tokens |
| `pipeline.py`, `ner.py`, `recognizers.py`, `resolution.py` | Detección e substitución |
| `registry.py`, `codigos.py` | Rexistro cifrado de correspondencias e códigos |
| `mosaic.py`, `risco_residual.py`, `categoria_especial.py` | Avisos para a revisión |

## Conversión

- **Sen anonimizar** non se importa `pipeline`, `ner` nin spaCy (hai unha proba que o garda): lese o documento e
  `markdown_ia.xerar` escribe o `.md`.
- **Anonimizando**, o mesmo texto lido pasa por `pipeline.anonimizar_texto_detallado` e a mesma función escribe o
  `.md`; do orixinal só se toma a estrutura. Os nomes de ficheiro e de cartafol tamén se anonimizan (só as persoas
  detectadas). Presentacións, HTML e correos quedan omitidos neste modo.
- **Nomes de saída:** `demanda.pdf.md`, ou `<nome anonimizado>.anonimizado.pdf.md`. Dúas saídas iguais da mesma
  execución levan contador.
- **Cabeceira** de cada `.md`: `orixe`, `paxinas`, `anonimizado`, `convertido`; anonimizando, tamén `revisado` e,
  se procede, `posibles_fugas`.
- **Aforro para IA** (por defecto): cabeceiras e pés repetidos unha vez, liñas partidas unidas e sen espazos de
  sobra. Pódese trocear un `.md` longo en partes con índice.
- **Escritura incremental:** cada `.md` gárdase en canto se converte. Cun só `.md` para todo o lote, vaise
  escribindo en `<nome>.md.parcial`; se o lote para, queda `<nome>.incompleto.md`.
- **`.zip`:** lese nun cartafol temporal; un `.zip` dentro doutro non se abre e unha execución descomprime como
  moito 2 GiB.

## Detección

Persoas físicas (spaCy, modelo en castelán `es_core_news_md`, con correccións para maiúsculas e apelidos
compostos) e identificadores con patróns propios (DNI/NIE, teléfono, correo, matrícula, enderezo, número de
colexiado, códigos de verificación e de referencia, número de expediente, rutas co usuario do equipo...). É
automática e **non garante atopalo todo**. Sen DNI que o confirme, un nome repetido nunca se fusiona: dálle un
código novo marcado para revisión. As exencións por cargo público e os avisos de efecto mosaico, risco residual e
categoría especial compróbaos a persoa que revisa. As decisións están en [`config/entidades.yaml`](../config/entidades.yaml).

## Revisión

Na pantalla, por defecto cada documento pasa pola revisión antes de gardarse. En modo automático non se detén: os
`.md` levan `revisado: non` e o resumo final lista os documentos con posibles fugas, cun botón «Revisar» que volve
abrir o documento e substitúe o seu `.md`. A liña de ordes é sempre automática.

## Rexistro de correspondencias

- Só se abre ao anonimizar. Por defecto, `Documentos/Reductor de tokens/datos_rexistro`: `rexistro.enc` e a
  auditoría, cifrados (Fernet). No mesmo cartafol de traballo vive `preferencias.json`.
- A clave gárdase no chaveiro do sistema (en Windows, Administrador de credenciais), servizo `reductor-de-tokens`; o
  marcador `clave.chaveiro` declara o servizo (liña `Servizo:`) e só se aceptan os dunha lista pechada
  (`registry.SERVIZOS_CHAVEIRO`). Sen chaveiro dispoñible, un rexistro novo garda a clave en `clave.key`.
- As persoas novas numéranse desde `500001` (`PERSOA_500001` / `PERSONA_500001`).
- **Copia desde a 1.3.0:** se aínda non hai rexistro propio e existe `Documentos/Anonimizador/datos_rexistro`, a
  primeira vez que se anonimiza cópiase (baixo o bloqueo do orixinal), compróbase que se descifra, gárdase a mesma
  clave nunha entrada nova do chaveiro e avísase. Non se copian as revisións pendentes (`sesions.enc`). O orixinal e
  a súa entrada non se borran nin se reescriben. Se a copia falla, **non se crea un rexistro baleiro** e non se
  anonimiza; converter sen anonimizar segue funcionando. Detalle en `rexistro_reductor.py`.
- As preferencias (idioma e modo anonimizado) cópianse ao arrancar se aínda non hai ficheiro propio.
- O programa non reverte: non amosa que persoa hai detrás dun código. Os códigos seguen o formato do motor e o
  programa que comparte o motor e ten a función de reversión pode abrir o rexistro.
- Desinstalar non borra nada de todo isto.

## Liña de ordes

```bash
PYTHONPATH=src python3 -m anonimizador.cli_conversor ENTRADA \
    [--anonimizar] [--un-solo-md] [--saida CARTAFOL] \
    [--rexistro CARTAFOL] [--chaveiro-sistema] \
    [--sen-aforro] [--sen-csv-aparte] [--trocear TOKENS]
```

`ENTRADA` é un ficheiro, un cartafol ou un `.zip`. Con `--rexistro` escóllese outro rexistro; un novo garda a clave
en ficheiro agás con `--chaveiro-sistema`.

## Desenvolvemento

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download es_core_news_md
PYTHONPATH=src python -m unittest discover -s tests
```

O OCR precisa o programa Tesseract (`spa`, `glg`, `eng`). Para probar sen tocar os datos reais do equipo, executar
cun `HOME` temporal e co chaveiro desactivado
(`PYTHON_KEYRING_BACKEND=keyring.backends.fail.Keyring`). Nas probas só datos inventados.

`requirements.txt` inclúe `click` porque spaCy o importa sen declaralo. Empaquetado:
[`instalador/README.md`](../instalador/README.md).

## Limitacións coñecidas

- A conversión pode perder ou alterar contido (táboas complexas, columnas, texto por OCR) e non recolle o que o
  documento garda fóra do texto visible (metadatos, obxectos incrustados).
- A detección usa un modelo en castelán tamén para o galego.
- Un enderezo sen número, un segundo apelido solto ou texto mal lido polo OCR poden quedar sen tapar.
- Mentres se conserve o rexistro, os `.md` anonimizados están seudonimizados, non anonimizados de forma
  irreversible.
