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
- `README.md`: provisional.
