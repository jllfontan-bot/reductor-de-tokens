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
src/anonimizador/ocr_dni.py
src/anonimizador/pdf.py
src/anonimizador/pdf_estrutura.py
src/anonimizador/pipeline.py
src/anonimizador/recognizers.py
src/anonimizador/registry.py
src/anonimizador/resolution.py
src/anonimizador/risco_residual.py
src/anonimizador/sen_consola.py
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
- `src/anonimizador/registry.py` (B3): o marcador `clave.chaveiro` declara o servizo do chaveiro (liña `Servizo:`)
  e só se aceptan os da lista pechada `SERVIZOS_CHAVEIRO` (`anonimizador-xuridico`, `reductor-de-tokens`; un
  marcador sen a liña é de `anonimizador-xuridico`); funcións `ler_marcador_chaveiro`, `texto_marcador_chaveiro` e
  `ler_clave_existente`; parámetros `servizo_chaveiro` e `numero_minimo` de `RexistroCorrespondencias`. O mesmo
  ficheiro, idéntico, no repo do Anonimizador: commit `de00e9f` (rama `claude/sad-bohr-5f9c94`).
- `src/anonimizador/textos/es.json` e `gl.json` (B3): `msx.servizo_descoñecido` e `msx.rexistro_sen_clave` (tamén en
  `de00e9f`) e, só aquí, `conversor.rexistro_copiado` e `conversor.rexistro_non_copiado`.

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
- Rexistro propio (B3): `rexistro_reductor.py` (novo: cartafol e servizo propios, migración que copia o rexistro
  compartido, numeración desde 500001 e, ao arrancar, copia do idioma e do modo do `preferencias.json`
  compartido se o propio aínda non existe); `arranque_conversor.NOME_CARTAFOL` = `Reductor de tokens`;
  `conversor.rexistro_por_defecto`, `cli_conversor`, `pantalla_conversor` e `templates/conversor.html` (aviso da
  copia e erro sen anonimizar); comentarios e textos do desinstalador en `instalador-conversor.nsi`,
  `Iniciar-Conversor.vbs` e `Iniciar-Conversor.command`. Probas: `test_migracion_rexistro` (nova),
  `test_rexistro_ubicacion_estable`, `test_arranque_conversor` e `test_conversor` (`TestRexistroPorDefecto`).
- Empaquetado e documentos (B4): `msix.yml` só coa etiqueta `msix-v*`; `montar_msix.py`, `crear-paquetes.sh`
  (obxectivos `windows`, `msix` e `mac`; sen Flask; o cartafol de wheels bórrase se cambia a lista) e
  `xerar_icona.py` só do Reductor; `test_montar_msix` adaptado. `click` engadido a `requirements.txt` e ao paquete:
  spaCy impórtao sen declaralo e antes só chegaba con Flask. `README.md`, `AVISOS-TERCEIROS.md`,
  `instalador/README.md` e `docs/TECNICO.gl.md` do Reductor; ficha, política e condicións da 1.4.0 como borrador;
  manual, capturas (sen rutas do equipo) e PDF.
