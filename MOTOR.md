# Motor compartido

Copia do motor do Anonimizador xurídico
(<https://github.com/jllfontan-bot/anonimizador-juridico>), tomada sen historial.

- **Commit de orixe:** `1fd87f3636b6ebceb58033da6548c88d5e497df0`
- **Data da copia:** 28/11/2026.
- **Estado na copia:** os 49 ficheiros da lista son idénticos aos do commit de orixe.

As dúas copias evolucionan por separado: unha corrección de fugas nunha **non chega soa á outra**.
O paquete Python segue chamándose `anonimizador` para poder pasar correccións dun repo a outro con
`git format-patch` e `git am` (`git am --reject` se o contexto xa diverxeu). Despois de pasar unha
corrección do motor hai que correr as probas no repo que a recibe e anotar aquí o commit de orixe.

Comprobar se un ficheiro do motor cambiou desde a copia (desde este repo):
`git log --oneline -- <ruta>`.

## Ficheiros do motor

```
config/entidades.yaml
datos/ine/LEEME.md
datos/ine/xerar_taboas.py
datos/lugares/LEEME.md
datos/lugares/xerar_lugares.py
ejemplos/declaracion.txt
ejemplos/informe.json
src/anonimizador/__init__.py
src/anonimizador/aforro_ia.py
src/anonimizador/categoria_especial.py
src/anonimizador/codigos.py
src/anonimizador/consola.py
src/anonimizador/copia_md.py
src/anonimizador/datos/apelidos_ine.tsv
src/anonimizador/datos/lugares_oficiais.tsv
src/anonimizador/datos/nomes_ine.tsv
src/anonimizador/etapas.py
src/anonimizador/follas_anonimizadas.py
src/anonimizador/formatos/ESCONDITES.md
src/anonimizador/formatos/__init__.py
src/anonimizador/formatos/_comun.py
src/anonimizador/formatos/_odf.py
src/anonimizador/formatos/correos.py
src/anonimizador/formatos/follas.py
src/anonimizador/formatos/formato_numero.py
src/anonimizador/formatos/paxinas_html.py
src/anonimizador/formatos/presentacions.py
src/anonimizador/idioma.py
src/anonimizador/imaxes.py
src/anonimizador/lectura.py
src/anonimizador/lugares_oficiais.py
src/anonimizador/markdown_ia.py
src/anonimizador/mosaic.py
src/anonimizador/ner.py
src/anonimizador/nomes_ine.py
src/anonimizador/ocr_captura.py
src/anonimizador/ocr_dni.py
src/anonimizador/pdf.py
src/anonimizador/pdf_estrutura.py
src/anonimizador/pipeline.py
src/anonimizador/recognizers.py
src/anonimizador/registry.py
src/anonimizador/resolution.py
src/anonimizador/risco_residual.py
src/anonimizador/sen_consola.py
src/anonimizador/sinaturas_manuscritas.py
src/anonimizador/taboas_pdf.py
src/anonimizador/temporales.py
src/anonimizador/textos/es.json
src/anonimizador/textos/gl.json
src/anonimizador/titulos_pdf.py
```

## Cambios no motor despois da copia

- `src/anonimizador/follas_anonimizadas.py` (B2): corrección H7, commit de orixe `fbfd6ae` do repo do Anonimizador
  (`claude/envio-partner-center-91ddbe`). Avisos propios para o agochado e os filtros das follas cando só se escribe
  o `.md` (`follas.aviso_md.*`).
- `src/anonimizador/textos/es.json` e `gl.json` (B2): as claves `follas.aviso_md.*` de `fbfd6ae`; quitadas as que só
  usa o Anonimizador (grupos `app`, `auto`, `comun`, `confirmado`, `contrasinal`, `desktop`, `exp`, `inicio`,
  `listado`, `pdf`, `reverter`, `titulo_xeral`, `zip`, `web` salvo `web.fragmento_non_atopado`, que usa a pantalla,
  `msx.webview2` e as `revisar.*` que a pantalla non usa); reescritas, sen nomear o anonimizador,
  `conversor.cli.{axuda_anonimizar,axuda_rexistro,axuda_chaveiro,rexistro}` e
  `pantalla_conversor.modo_revisar_axuda`. As demais `msx.*` quedan: son mensaxes de módulos do motor.
  Ao pasar desde o outro repo unha corrección que toque os textos, `git am` pode non aplicar: `--reject`.
- `src/anonimizador/registry.py` (B3, `de00e9f`): o marcador `clave.chaveiro` declara o servizo do chaveiro (liña
  `Servizo:`), con lista pechada `SERVIZOS_CHAVEIRO`; parámetros `servizo_chaveiro` e `numero_minimo`. Co rexistro
  compartido (D6) o Reductor non os usa: abre sempre cos valores por defecto (`anonimizador-xuridico`, desde 1).
  Mesmo ficheiro no Anonimizador 1.2.0: commit `e571d71` (rama `claude/envio-partner-center-91ddbe`).
- `src/anonimizador/textos/es.json` e `gl.json` (B3): `msx.servizo_descoñecido` e `msx.rexistro_sen_clave` (tamén en
  `e571d71`); `msx.rexistro_formato_novo` (número de formato, D7).
- `src/anonimizador/pdf_estrutura.py` e `tests/test_pdf_estrutura.py` (C2): corrección `846627d` do repo do
  Anonimizador (xa en `main`): `cargar_pdf_estruturado` le o PDF enteiro en memoria para que Windows non deixe
  bloqueado o orixinal. Das probas novas pasan as dúas do motor; a da interface web non se trae.
- Revisado o 29/11 con `git log fbfd6ae..main -- src tests` no outro repo (`main` en `51420c4`): `846627d`,
  `e571d71` e `6f1437b` (número de formato, xa en `main`). O código dos tres está aquí; de `e571d71` non se trae
  `tests/test_servizo_chaveiro.py` (proba a reversión desde o Anonimizador, descartada por D6).
- **Idiomas (opción A, F1, 12/12/2026): `idioma.py` e `textos/*.json` xa NON son iguais aos do Anonimizador.**
  `idioma.py`: `IDIOMAS = {en, es, gl}`, `POR_DEFECTO = "en"`, detección do idioma do sistema
  (`idioma_do_sistema`), regra dos usuarios antigos (`datos_rexistro` sen idioma decidido -> `es`, gardado) e
  cadea de respaldo idioma -> en -> es. `textos/en.json` (novo; en F1 copia provisional de `es.json`) e a táboa
  `en` de `formatos/_comun.py`. Tamén tocan `aforro_ia.py` (`_MARCAS_PAXINA` con `en`) e `pipeline.py` (prefixo
  `PERSOA` só en galego). `preferencias.json` pode levar `idioma_auto: true` e `idioma: "en"`; o Anonimizador
  le `en` como `es` (`idioma.py` de alá). Ao pasar correccións que toquen estes ficheiros, `git am --reject` e
  repasar a man; non copiar `idioma.py` nin `textos/*.json` enteiros desde o outro repo.

## Contrato do rexistro (D6)

O Reductor e o Anonimizador escriben no MESMO rexistro cifrado (`Documentos\Anonimizador\datos_rexistro`, mesmo
`rexistro.lock` e mesma entrada `anonimizador-xuridico` do chaveiro), e a Store actualiza cada programa pola súa
conta. Por iso `registry.py` ten que ser **idéntico** nos dous repos: se cambia, cámbiase nos dous no mesmo día e
anótase aquí o hash novo (a proba `test_contrato_rexistro` compárao).

- `registry.py` SHA-256: `7819cf9de93478780d1a2d46b0e2bbbb06d2aabaea21652a1d56cb0dd154c5bb`
  (o mesmo ca no Anonimizador 1.2.0 e no Reductor 1.3.0, rama `claude/envio-formato-rexistro`; o anterior,
  `0bb1457e…`, era o de `e571d71`, sen número de formato).
- Campos descoñecidos: `_cargar_estado` le o JSON enteiro e `_gardar_estado` volve escribir o dicionario enteiro,
  así que os campos que engada unha versión máis nova (no nivel superior ou dentro de cada persoa) consérvanse. Non
  se manteñen ao día: un índice novo quedaría desfasado se o escribe unha versión vella. Para iso é o número de
  formato.
- **Número de formato** (D7, metido o 29/11/2026 nos dous programas á vez: Anonimizador 1.2.0, Reductor 1.3.0 e
  1.4.0): campo `formato` dentro de `rexistro.enc`, `FORMATO_REXISTRO = 1`. Un programa **non abre** un rexistro cun
  formato máis novo ca o seu (nin le nin escribe; o ficheiro queda intacto) e pide actualizar
  (`msx.rexistro_formato_novo`). Un rexistro sen o campo é do formato 1 e pasa a levalo ao gardar. As versións
  anteriores (Anonimizador 1.1.x, Reductor 1.2.0) non o coñecen pero consérvano; tampouco se protexen, así que
  subir o formato ten que contar con que aínda poidan estar instaladas. Proba: `test_formato_rexistro.py`, igual
  nos dous repos.

- `src/anonimizador/pdf_estrutura.py` e `tests/test_pdf_fugas_criticas.py` (30/11/2026, 1.4.1): fuga coas
  palabras convertidas nun só camiño; commit de orixe `50ab3fd` do repo do Anonimizador
  (`fuga-trazos-vectoriais`). No Reductor non saían datos: faltaba ese texto no `.md`.
- `pdf_estrutura.py`, `sinaturas_manuscritas.py` (novo) e as súas probas (30/11/2026): segunda pasada de OCR
  (`99e73f8`), que si afecta ao `.md`, e sinaturas manuscritas (`19b3998`), que só actúa ao gardar un PDF: o
  Reductor non escribe PDF e tráese para que o motor non diverxa.
- `pdf_estrutura.py` (30/11/2026): as palabras debuxadas dunha liña léense xuntas (`f6de18d`); no Reductor, o nome partido
  quedaba sen anonimizar no `.md`.
- `ocr_captura.py` (novo), `pdf_estrutura.py`, `pipeline.py`, `taboas_pdf.py`, `follas_anonimizadas.py`, `ner.py`,
  `copia_md.py` e `tests/test_csv_e_capturas.py` (04/12/2026, 1.4.2): columnas de persoa e documento en táboas de
  texto e .csv, e lectura reforzada das capturas; commits de orixe `d67e04f`, `9c7053b`, `4144b6b` e `dde9fd3` do repo do
  Anonimizador. No `.md`, as celas dunha fila dunha captura van na mesma liña. Os cambios de `pipeline.py` para as
  imaxes de .docx/.odt só actúan ao gardar ese formato: o Reductor non o fai.

- `lector_imaxes.py` e `diagnostico.py` (novos), `ocr_captura.py`, `pdf.py`, `pdf_estrutura.py`, `pipeline.py` e
  `tests/test_idiomas_ocr.py` (24/12/2026): caídas do lector de imaxes; commit de orixe `42b0982` do repo do Anonimizador
  (`msix-v1.2.3`). `lector_imaxes.py` é idéntico. `diagnostico.py` NON: `informe` recibe o nome do programa e `fallo` non
  mira `ZipRexeitado` (importaría `pipeline`, e o modo sen anonimizar non pode cargar o NER). Revisado o mesmo día: entre a
  1.2.2 e a 1.2.3 non hai no outro repo ningunha outra corrección do motor.

- `taboas_pdf.py`, `follas_anonimizadas.py`, `lectura.py`, `pdf_estrutura.py`, `ner.py`, `resolution.py`, `recognizers.py` e
  `tests/test_taboas_xiradas.py` (novo) (24/12/2026): FUGA nas táboas xiradas (rótulos en columna, unha persoa por columna)
  e nas táboas normais de .docx/.odt, que non pasaban pola detección por columnas.
  Feito AQUÍ e pasado ao Anonimizador na súa rama local `fugas-taboas` (sen publicar: a 1.2.3 ten a mesma fuga).
- `pdf_estrutura.py` (`_lectura_abonda`) e `tests/test_pdf_fugas_criticas.py` (24/12/2026): FUGA nos escaneos xirados ou do revés, que se
  daban por ben lidos sen endereitar. Tamén pasado a `fugas-taboas`.

## Cambios fóra do motor respecto ao commit de orixe

- `arranque_conversor.py`: arranque propio; leva `NOME_CARTAFOL`, `raiz_instalacion`, `cartafol_documentos` e
  `preparar_entorno`, que viñan de `arranque_windows.py` (non se copia). `conversor.py` e `pantalla_conversor.py`
  impórtanos de aí.
- `VERSION` e `conversor.VERSION`: 1.4.0.
- `requirements.txt`: sen `flask`.
- `tests/test_conversor.py`: importa `arranque_conversor` no canto de `arranque_windows`.
- `tests/test_fugas_follas.py`: sen os 5 casos da interface web (impórtano `test_fugas_follas_reductor` e
  `test_fugas_ods`).
- `tests/test_version.py`: novo.
- `conversor.py` e `tests/test_fugas_follas_reductor.py` (B2): corrección H7 (`fbfd6ae`).
- `pantalla_conversor.URL_CODIGO` (B2): `https://github.com/jllfontan-bot/reductor-de-tokens` (o repositorio aínda
  non existe en GitHub).
- `instalador/windows/instalador-conversor.nsi` (B2): `TXT_UN_FIN` e `TXT_UN_BENVIDA` sen nomear o anonimizador.
- Probas mixtas traídas de `1fd87f3` sen os casos da web, da liña de ordes e do arranque do Anonimizador (B2). Mesmo
  nome ca na orixe: `test_cartafol_e_saida`, `test_categoria_especial`, `test_consola`, `test_copia_markdown`,
  `test_formato`, `test_idioma` (máis unha proba nova: as claves citadas no código existen), `test_markdown_ia`,
  `test_membretes_e_clave`, `test_pantalla_conversor`, `test_pdf_estrutura`, `test_progreso_e_explorador`,
  `test_reversion`. Reescritas sobre o motor, sen web: `test_revision_decisions`, `test_sesions_persistentes`,
  `test_zip_en_cartafol`, `test_rexistro_ubicacion_estable`. Nova: `test_arranque_conversor` (de
  `test_arranque_windows`).
- Rexistro compartido (B3′, D6): desfeitos `e6434d4` (rexistro propio e migración) e `3cbc7a4` (copia das
  preferencias), agás `registry.py` e as dúas `msx.*` que usa. O Reductor volve a `Documentos\Anonimizador\datos_rexistro`,
  á entrada `anonimizador-xuridico` do chaveiro e á numeración desde 1. Probas: `test_rexistro_ubicacion_estable`
  (recuperada) e `test_contrato_rexistro` (nova: hash, servizo e numeración por defecto, campos descoñecidos).
- Empaquetado e documentos (B4): `msix.yml` só coa etiqueta `msix-v*`; `montar_msix.py`, `crear-paquetes.sh`
  (obxectivos `windows`, `msix` e `mac`; sen Flask; o cartafol de wheels bórrase se cambia a lista) e
  `xerar_icona.py` só do Reductor; `test_montar_msix` adaptado. `click` engadido a `requirements.txt` e ao paquete:
  spaCy impórtao sen declaralo e antes só chegaba con Flask. `README.md`, `AVISOS-TERCEIROS.md`,
  `instalador/README.md` e `docs/TECNICO.gl.md` do Reductor; ficha, política e condicións da 1.4.0 como borrador;
  manual, capturas (sen rutas do equipo) e PDF.
- `pantalla_conversor.py` (C2): os erros ao converter e ao confirmar unha revisión van á pantalla no idioma
  escollido e sen o nome da excepción diante (só se amosa se a excepción non trae texto). Proba:
  `test_pantalla_conversor.TestErrosNaPantalla`. No repo do Anonimizador non se cambiou nesta fase.
- Caídas do lector de imaxes (24/12/2026), sobre `42b0982` pero propio: `conversor.LectorParado` e `Resultado.fallos`;
  `pantalla_conversor.py`, `conversor.html` e `cli_conversor.py` (evento `parado`, informe técnico só cando falla o lector de
  imaxes); `arranque_conversor.rexistro_de_peches` (`reductor-peches.log`, no canto dos dous logs do Anonimizador); textos
  `ocr.*` con outra redacción (aquí tamén se converte sen anonimizar). Probas: `test_lector_caido.py`, reescrita sen web.
