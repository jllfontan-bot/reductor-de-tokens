# ESTADO — Inglés como idioma preferente del Reductor de tokens

> **Datos de Partner Center (12/12/2026):** cerca del 50 % de las descargas son de España, y la
> mayoría de las demás de países de habla hispana. **Esto no indica falta de interés:** la ficha y
> la app solo están en castellano y gallego, así que quien habla inglés no la encuentra o no la
> entiende. Las descargas no pueden medir una demanda en inglés que hoy no se atiende.
> Por eso se sigue adelante con la opción A (ver Decisiones).

F1 a F6 hechas: la 1.5.0 está en `main` y publicada en la Microsoft Store. **En curso: caídas del lector de imágenes**
(rama `claude/lector-imaxes-caidas-7694cd`, ver el final).
Sin push ni etiquetas `msix-v*` sin permiso del usuario.

## Decisiones (12/12/2026)

- **Alcance: todo.** Pantalla, CLI, mensajes, manual, instaladores, ficha de la Store,
  notas de Partner Center y textos legales.
- **Idioma según el sistema.** Si hay una preferencia guardada (`preferencias.json` o
  `ANONIMIZADOR_IDIOMA`), se usa esa. Si no, la app usa castellano cuando el sistema está
  en castellano, gallego cuando está en gallego, e inglés en cualquier otro caso
  (`POR_DEFECTO = "en"`).
- **El motor no trata documentos en inglés** (comprobado el 12/12/2026):
  - Anonimizar usa el modelo spaCy `es_core_news_md` (`ner.py`), las listas del INE, los
    patrones de DNI/NIE y las palabras funcionales en castellano y gallego. Los nombres
    ingleses y los identificadores extranjeros no se detectan de forma fiable.
  - OCR: `pdf.py:26` prueba primero `spa+glg`. El paquete trae `eng.traineddata`, pero
    solo se usa si no está `spa`.
  - Reducir tokens funciona con cualquier texto, aunque las heurísticas de `aforro_ia.py`
    (contadores de página, abreviaturas) son las del castellano y el gallego.
- **Opción A, decidida por el usuario.** Interfaz y documentación en inglés, con el motor
  igual. Dos mejoras pequeñas: OCR `spa+glg+eng` y la heurística «Page N of M». La pantalla y
  la ficha de la Store dirán claramente que anonimizar es solo para documentos en castellano
  y gallego. La opción B (motor en inglés) queda descartada: excede lo que se puede mantener.
- **Misma app en la Store, no una nueva.** Los usuarios actuales conservan su idioma (ver F1 y F5).
- **Usuarios actuales (aprobado por el usuario el 12/12/2026, implementado en F1):** si existe
  `datos_rexistro` y no hay idioma guardado, se guarda `es`, para que nadie vea cambiar el idioma al
  actualizar. La marca `idioma_auto: true` en `preferencias.json` evita que un usuario nuevo pase por
  antiguo cuando se le cree su registro.
- `idioma.py` y `textos/*.json` dejan de ser iguales a los del Anonimizador. Hay que
  apuntarlo en `MOTOR.md`. El Anonimizador comparte `preferencias.json`: si lee `"en"`, pasa
  a `es` (`idioma.py:69`), así que no se rompe, pero hay que comprobarlo en la fase 6.
- **Nombres fijos (decidido por el usuario el 13/12/2026):** `<nombre>.indice.md`,
  `<nombre>.incompleto.md` y la opción `--rexistro` mantienen sus nombres en todos los idiomas.
- **Ortografía inglesa (decidido por el usuario el 13/12/2026):** británica con -ize (*licence*,
  *cancelled*, *anonymize*, *untick*), en la app, el manual y la ficha de la Store.
- **Nombre de la app en inglés (decidido por el usuario el 13/12/2026):** se mantiene «Reductor de
  tokens», sin traducir, también en el paquete MSIX en-US y en el instalador. No se entrecomilla.
- **«DNI» y «NIE» (decidido por el usuario el 13/12/2026):** sueltos, entre comillas (“DNI”); la primera
  vez que sale en el manual, con una explicación breve. Etiquetas en ejemplos: las que escribe de verdad
  el programa, entrecomilladas.
- **Ficha es-ES bilingüe (decidido por el usuario el 13/12/2026):** la Store enseña hoy la ficha en castellano en
  Reino Unido, Francia y Alemania, y Microsoft no documenta qué ficha usa de respaldo. La descripción es-ES lleva
  debajo un bloque «ENGLISH» con la descripción en-US (texto plano: Partner Center no admite columnas). Las fichas es y
  gl dicen «Interfaz en inglés, castellano o gallego».
- **Términos sin traducción al inglés (decidido por el usuario el 13/12/2026):** donde no hay
  traducción, el término en castellano va entre comillas tipográficas (“…”, las de `en.json`):
  términos jurídicos o administrativos españoles sin equivalente y etiquetas que el programa escribe
  en castellano (`PERSONA_000001`, `[TELÉFONO]`). Las siglas ya explicadas en inglés («Spanish Data
  Protection Agency (AEPD…)») quedan como están; huecos y claves no se tocan. Si hay duda de si un
  término «tiene traducción», se hace una lista y se pregunta antes de cambiarlo.

- **EUPL solo en castellano (decidido por el usuario el 13/12/2026; sustituye a la decisión anterior de incluir el
  texto inglés):** no se incluye el texto oficial en inglés. «About» en inglés sigue enseñando `LICENCIA-EUPL-1.2.txt`
  (castellano), y `acerca.ver_licenza_eupl` avisa de que es el texto oficial en castellano y de que, según el art. 13
  de la EUPL, todas las versiones lingüísticas aprobadas por la Comisión tienen idéntico valor (frase comprobada en
  `LICENCIA-EUPL-1.2.txt`, art. 13). Dentro de ese desplegable, en inglés, antes del texto castellano, un enlace a la
  página oficial de la UE con el texto en inglés (`URL_EUPL_EN`, `abrir_eupl_ingles`); la política de privacidad lo
  cuenta entre lo que se abre en el navegador (decidido por el usuario el 13/12/2026).

## Fases — opción A completa (decidido por el usuario el 12/12/2026)

Se hacen las seis fases, F1 a F6, sin nada aplazado: la primera versión en inglés sale con el
manual y con una traducción de cortesía de los textos legales.

### F1 — Núcleo de idiomas · Modelo: Sonnet · Esfuerzo: medio
- `src/anonimizador/idioma.py`:
  - `IDIOMAS` pasa a `{"en","es","gl"}` y `POR_DEFECTO` a `"en"`.
  - Detección del idioma del sistema:
    - Windows: `GetUserDefaultUILanguage` con ctypes.
    - Mac: `AppleLanguages`.
    - Si no se puede: `LANG` o `locale`.
  - La cadena de respaldo (`:109`, `:118`) deja de estar fijada a gl/es: será idioma → en → es.
- `formatos/_comun.py:24-82`: añadir la tabla `en`, y que `t()` no falle con un idioma desconocido.
- Otros puntos con es/gl fijos: `aforro_ia.py:49`, `pipeline.py:650`.
- Tests:
  - `test_idioma.py:40-41`: el defecto pasa a `en`, y se prueba la detección con el sistema simulado.
  - La paridad de claves y huecos (`:129-135`) cubre los tres idiomas.
- En esta fase, `en.json` puede ser provisional (copia de `es.json`).
- **Usuarios actuales:** si no hay preferencia guardada pero la app ya se usó antes (existe
  `Documentos\Anonimizador` o un rexistro previo), guardar el idioma con el que venían
  funcionando (`es` o `gl`) en vez de detectar el del sistema. Así nadie la ve cambiar de
  idioma al actualizar, aunque su Windows esté en inglés.
- **Hecho:** tests verdes con `PYTHONPATH=src python3 -m unittest discover -s tests` y commit.
- **Corte:** tras el commit.

### F2 — Traducir pantalla, CLI y salida · Modelo: Sonnet (repaso con Opus) · Esfuerzo: medio
- `textos/en.json`: las 237 claves, unas 2.200 palabras.
- Textos que el motor escribe en el `.md` (portada, marcas de página, índice).
- Heurísticas en inglés en `aforro_ia.py:217-310`: «Page N of M» y abreviaturas.
- `templates/conversor.html:112-115`: botón English primero, y el JS (`:225`, `:556-559`).
- `pantalla_conversor.py:55,90`: mapa del manual con `en` (el PDF llega en F3).
- Aviso junto a la casilla de anonimizar (en los tres idiomas): detecta nombres y
  documentos de identidad solo en textos en castellano y gallego.
- OCR: `pdf.py:26` pasa a `spa+glg+eng`. Hay que probar que no empeora los escaneos en castellano.
- **Hecho:** pantalla probada en los tres idiomas, tests verdes y commit.

### F3 — Manual en inglés · Modelo: Sonnet · Esfuerzo: medio
- `docs/fonte/10-…en.html`, a partir del castellano (unas 2.100 palabras).
- Capturas en `docs/fonte/img/en/conversor/`: añadir `en` a `capturar_pantallas_conversor.py`
  y a `datos_exemplo.py`.
- PDF en `docs/en/`: añadir `en` a `xerar_pdfs.py:28-31`.
- **Hecho:** PDF generado y enlazado desde la pantalla, y commit.

### F4 — Instaladores · Modelo: Sonnet · Esfuerzo: medio
- `instalador/msix/AppxManifest-conversor.xml:33-48`: `en-US` como primer recurso (el
  idioma por defecto del paquete) y descripción en inglés.
- `montar_msix.py:89` y `crear-paquetes.sh:403-404,473-475`: copiar también `docs/en/10-*.pdf`
  (el manual en inglés de F3) y añadirlo a `test_montar_msix.py:54`. En el `.nsi:273-275`, acceso
  directo al manual en inglés.
- `instalador/windows/instalador-conversor.nsi:89-127`: las 22 macros `TEXTO` con versión en inglés.
- Nombre de la app: se mantiene «Reductor de tokens» (decidido el 13/12/2026, ver Decisiones).
- **Hecho:** paquetes de prueba generados y commit.

### F5 — Store y textos legales · Modelo: Opus · Esfuerzo: alto
- **Misma app, no una nueva** (lo decidió el usuario el 12/12/2026). La Store enseña a cada usuario la ficha
  en su idioma: las de es y gl no cambian. Las novedades en castellano y gallego dirán «ahora
  también en inglés; si usas la app en castellano o gallego, no cambia nada». Antes de publicar,
  comprobar en la documentación de Partner Center qué ficha ve quien tiene Windows en otro
  idioma (francés, alemán…).
- Ficha en-US en `docs/store/ficha-store-conversor.md`, sin mover ni renombrar `docs/store/*`.
- La ficha en inglés tiene que dejar claro que anonimizar es solo para documentos en castellano y gallego.
- `politica-privacidad-conversor.md` y `condiciones-de-uso-reductor.md` en inglés, como
  traducción de cortesía: el texto dirá que manda la versión en castellano. El usuario tiene
  que aprobar la traducción.
- Notas de Partner Center y JOINUP (en el pendrive: `continuar-20261204/documentos/…`) y
  capturas de la ficha en inglés.
- **Hecho:** textos aprobados por el usuario y commit.

### F6 — Prueba en Windows y versión · Modelo: Sonnet · Esfuerzo: medio
- Subir la versión (1.5.0, decidida por el usuario el 13/12/2026), montar el MSIX y el .exe de prueba y probar:
  - con el sistema en inglés, en castellano y en gallego;
  - con una preferencia ya guardada;
  - que el Anonimizador sigue bien con `"en"` en `preferencias.json`.
- **Hecho:** pruebas anotadas. Push y envío a la Store solo con permiso del usuario.

## Hecho
- 12/12/2026: exploración. Clon local actualizado (`main` 49d57d2 → d0151ce), rama creada y este plan.
- 12/12/2026 — **F1 hecha** (núcleo de idiomas):
  - `idioma.py`: `IDIOMAS={en,es,gl}`, `POR_DEFECTO="en"`, `idioma_do_sistema()` (Windows
    `GetUserDefaultUILanguage`, Mac `AppleLanguages`, si no `LANG`/`locale`; cacheada), respaldo
    idioma → en → es en `t()` y `textos_con_prefixo()`, `textos()` devuelve `{}` con idioma desconocido.
    Código de persona `PERSONA_` también en inglés (el motor solo anonimiza es/gl).
  - Usuarios actuales: sin `idioma` guardado y con `datos_rexistro` en la carpeta de trabajo → se guarda
    `es` (era el único defecto de las versiones anteriores; el gallego ya lo guardó quien lo eligió).
    **Detalle de diseño:** `main()` crea `Documentos\Anonimizador` antes de arrancar, así que esa carpeta
    existe siempre y no sirve de señal; se usa `datos_rexistro`. Para que un usuario nuevo no pase por
    «antiguo» cuando se cree su registro, la primera decisión escribe `idioma_auto: true` en
    `preferencias.json` (un usuario nuevo sigue el idioma del sistema, no se le guarda `idioma`).
  - `formatos/_comun.py`: tabla `en` y `t()` con respaldo; `aforro_ia.py`: marcas de página también `en`;
    `pipeline.py`: prefijo `PERSOA` solo en gallego.
  - `textos/en.json`: provisional (copia de `es.json`); la traducción es de F2.
  - Tests: `test_idioma.py` (defecto `en`, detección simulada en Windows/Mac/locale, regla de usuarios
    actuales, paridad de los tres idiomas). `MOTOR.md` anota que `idioma.py` y `textos/*.json` divergen.
  - Pendiente para F2: `aforro_ia.py` sigue con los textos `copia_md.*` en `en`=copia de `es` hasta traducir;
    el selector de idioma de la pantalla (`conversor.html`, `pantalla_conversor.py:208`) aún no ofrece English.
- 12/12/2026 — **F2 hecha** (pantalla, CLI y salida):
  - `textos/en.json`: las 237 claves traducidas (borrador de Sonnet; repasado con Opus, ver abajo).
    Cabecera del `.md`, índice y marcas de página salen del mismo fichero. Clave nueva
    `conversor.anonimizado` (en los tres idiomas; antes la cabecera llevaba `anonimizado:` fijo) y
    `pantalla_conversor.aviso_idiomas_anon` (aviso junto a «Convertir anonimizando», en en/es/gl).
  - `aforro_ia.py`: «Page N of M» ya lo cubría `_CONTADOR_PAXINA` desde F1; se añaden abreviaturas
    inglesas (sin «no.», que choca con «no» al final de frase en castellano) y comienzos de bloque
    `Chapter/Section/Appendix/Schedule/Clause/Whereas` (solo con mayúscula inicial, para no romper
    frases que continúan). Tests nuevos en `test_aforro_ia.py`.
  - `conversor.html`: botón English primero; `pantalla_conversor.py`: `MANUAL["en"]` apunta al PDF en
    castellano hasta F3 (respaldo) y `manual_de_uso()` usa `MANUAL.get(idioma, es)`.
  - OCR: `_IDIOMAS_PREFERIDOS = ("spa+glg+eng", "spa+glg", "spa", "eng")`. Comprobación: 36 páginas
    sintéticas (castellano, gallego e inglés; 4 tipografías × 3 niveles de ruido/desenfoque/giro),
    word-accuracy con tesseract 5, `spa+glg` frente a `spa+glg+eng`: es 0,918 → 0,921; gl 0,920 →
    0,918; en 0,863 → 0,868. Las diferencias son de ±1 palabra por página, sin degradación sistemática
    (los casos ilegibles lo son con ambas). **Límite:** texto sintético, no escaneos reales; conviene
    probar un escaneo real en castellano en F6.
  - Pantalla probada con el navegador (página real con `api` simulada) en en, gl y es.
  - Tests: 1.335, solo fallan los 2 de `test_copia_md_sen_debuxos` (pymupdf/`find_tables()`, previos).
  - Pendiente: F3 (manual en inglés y PDF en `docs/en/`).
- 12/12/2026 — **Repaso de `en.json` con Opus** (35 de 239 claves; huecos, HTML y saltos iguales a `es.json`):
  - Terminología fijada para F3 y F5: «registro de correspondencias» → *mapping register*
    (antes *correspondence register*, que en inglés suena a registro de cartas); «tapar» → *hide*;
    «índice» → *Contents* / *table of contents* (en inglés *index* es el índice alfabético);
    «cargo» → *office*; «número suelto» → *Stray number*; ortografía británica con -ize
    (*licence*, *cancelled*, *anonymize*).
  - AEPD explicada (*Spanish Data Protection Agency (AEPD, …)*); aviso de idiomas: *names and ID
    numbers (DNI, NIE) in Spanish and Galician texts*. Licencia: *at your option* (fórmula habitual);
    sin cambios de sentido en los textos legales y de privacidad.
  - El nombre de la app sigue «Reductor de tokens» en `conversor.nome` (decisión de F4).
  - Los nombres de fichero `.incompleto.md` e `.indice.md` y la opción `--rexistro` siguen en gallego/
    castellano porque están fijos en el código.
  - Tests: 1.335, solo fallan los 2 previos de `test_copia_md_sen_debuxos`.
- 13/12/2026 — Dudas del repaso decididas por el usuario: aviso «solo para documentos en castellano y
  gallego» también en `conversor.cli.axuda_anonimizar` de es/gl; nombres fijos y ortografía en
  Decisiones; EUPL en inglés a la F5. El nombre de la app sigue pendiente (F4).
- 13/12/2026 — **F3 hecha** (manual en inglés):
  - `docs/fonte/10-user-manual.en.html` (a partir del castellano, unas 2.400 palabras) → PDF
    `docs/en/10-User-manual.pdf` (10 páginas). `MANUAL["en"]` apunta a él.
  - El manual avisa en tres sitios (sección 01, sección 06 y preguntas frecuentes) de que anonimizar
    solo detecta nombres y números de identidad (DNI, NIE) en textos en castellano y gallego. Por eso
    los ejemplos usan el expediente en castellano: `datos_exemplo.TEXTOS["en"] = TEXTOS["es"]`.
  - Capturas en `docs/fonte/img/en/conversor/` con `capturar_pantallas_conversor.py en` (pantalla en
    inglés, documentos en castellano, `locale` en-GB); `xerar_pdfs.py 10en`.
  - Los códigos y etiquetas de lo anonimizado siguen en castellano en inglés (`PERSONA_000001`,
    `[TELÉFONO]`, `idioma.etiqueta()`): el manual lo explica. El sufijo `.anonimizado` es fijo.
  - Errores claros encontrados en las capturas y corregidos: `en.json` «1 people» →
    `{persoas} person(s)` (`doc_resumo`) y `{n} possible undetected leak(s)` (`doc_fugas`);
    `formatos/_comun.py` (tabla `en`): comillas «» → “”, plurales con «(s)» (filas, columnas, imágenes,
    adjuntos: salía «1 attachments») y *colour*.
  - La barra de progreso escribe «25 %» con espacio en todos los idiomas (`conversor.html:302`);
    en inglés lo normal es «25%». El usuario decidió el 13/12/2026 dejarlo así.
  - Pendiente para F4: meter `docs/en/` en los paquetes (ver F4).
  - Tests: 1.335, solo fallan los 2 previos de `test_copia_md_sen_debuxos`.
- 13/12/2026 — **F4 hecha** (instaladores) y regla de los términos sin traducción:
  - Regla de las comillas: revisados `en.json`, la tabla `en` de `formatos/_comun.py` y el manual. Solo
    hacía falta en el manual (sección 06): “`PERSONA_000001`”, “`[TELÉFONO]`” entre comillas (PDF
    regenerado; las capturas no cambian). Dejados tal cual: nombres de fichero/carpeta literales
    (`.anonimizado`, `.incompleto.md`, `Documents\Anonimizador`, `preferencias.json`…), «LAJ» (ya
    explicado: *court clerk/LAJ*), AEPD, y los ejemplos «Calle Real, 5» y `[ADDRESS]`/`[AGE]`.
    Dudas resueltas por el usuario el 13/12/2026: «DNI» (y «NIE») suelto va entre comillas, “DNI”, en
    `en.json` y en el manual; la primera vez en el manual lleva explicación (*Spanish national ID card*).
    El ejemplo de `revisar.engadir_texto` usa etiquetas que el programa escribe de verdad
    (`idioma.etiqueta`): “[DIRECCIÓN]” y “[TELÉFONO]”. **No existe etiqueta de edad** (`[EDAD]` solo
    aparece en el ejemplo de `es.json`, `revisar.engadir_texto`): pendiente de avisar al usuario.
  - MSIX: `en-US` primer `<Resource>` (idioma por defecto) y `Description` en inglés
    (`AppxManifest-conversor.xml`). Límite: el manifiesto sin `resources.pri` solo admite una
    descripción, así que es la inglesa para todos; DisplayName «Reductor de tokens» igual.
  - `montar_msix.py` y `crear-paquetes.sh` (staging Windows y paquete Mac) copian también `docs/en/10-*.pdf`;
    `test_montar_msix.py` lo comprueba.
  - NSIS: instalador **multiidioma** (antes era uno solo, gallego si había `Galician.nlf`, si no
    castellano). Ahora `MUI_LANGUAGE` English (primero = respaldo), Galician (si hay `.nlf`) y Spanish; NSIS
    elige el idioma de la interfaz de Windows. La macro `TEXTO id en gl es` lleva las 22 cadenas en
    inglés; `VIAddVersionKey` por idioma; el acceso al manual enseña el PDF del idioma del instalador
    (`$LANGUAGE`); el desinstalador borra `*.lnk` del cartafol de Inicio porque el nombre del acceso
    depende del idioma de Windows en ese momento.
  - Paquetes de prueba generados desde este Mac: `build/proba/Reductor-de-tokens-Instalador-PROBA.exe`
    (583 MB, sin comprimir) y árbol MSIX en `build/msix` (con `docs/en/`, manifiesto en-US). **No se puede
    desde el Mac:** empaquetar el `.msix` firmado (lo hace CI con `msix-v*`) ni ejecutar el instalador.
    Para F6 en Windows: probar el instalador con Windows en inglés, gallego y castellano (idioma de los
    textos y acceso al manual), instalar/desinstalar y que no queden accesos huérfanos, y el MSIX
    con descripción y manual en inglés.
  - Tests: 1.335, solo fallan los 2 previos de `test_copia_md_sen_debuxos`.
- 13/12/2026 — **F5 hecha** (Store y textos legales; textos aprobados por el usuario el 13/12/2026):
  - **Ficha en-US** en `docs/store/ficha-store-conversor.md` (descripción 3.573 caracteres, corta 252, 17
    características, novedades, capturas con pies, copyright y términos de licencia en inglés). Deja claro en un
    apartado propio, en la descripción corta, en una característica y en las novedades que anonimizar es solo para
    documentos en castellano y gallego. Novedades es/gl: «Ahora también en inglés… si usas la app en castellano o
    gallego, no cambia nada». Fichas es/gl: «Interfaz en inglés, castellano o gallego»; la es-ES lleva además el
    bloque «ENGLISH» (6.613 de 10.000 caracteres; ver Decisiones).
  - **Qué ficha ve quien tiene la Store en otro idioma:** la documentación de Partner Center no lo dice (fuentes
    citadas en la ficha). Comprobado el 13/12/2026 en apps.microsoft.com: Francia (`hl=fr-FR`), Alemania y Reino Unido
    (`hl=en-GB`) ven la ficha en castellano. **F6/tras publicar:** volver a mirarlo con la ficha en-US ya publicada.
    La `Description` del MSIX (única, en inglés) no es la de la ficha: no afecta a la Store.
  - **Textos legales:** traducción de cortesía al inglés al final de `politica-privacidad-conversor.md` y
    `condiciones-de-uso-reductor.md` (manda la versión en castellano; enlace «English version below» arriba).
    La política se actualiza en los tres idiomas (fecha 13/12/2026): qué guarda `preferencias.json` (idioma elegido
    o del sistema, marca `idioma_auto`, castellano para usuarios antiguos) y el enlace a la EUPL en inglés entre lo
    que se abre en el navegador. Las condiciones no cambian en castellano/gallego (siguen con fecha 29/11/2026).
  - **EUPL:** solo el texto castellano en el paquete; en inglés, aviso del art. 13 y enlace a la página oficial de
    la UE (`URL_EUPL_EN`, `abrir_eupl_ingles`, clave `acerca.eupl_ingles` en los tres idiomas). Probado en la
    pantalla real (el enlace abre la página de la UE).
  - **Pendrive** (`…/continuar-20261204/documentos/reductor-ingles/`): `TEXTOS-PARTNER-CENTER.md`, `TEXTOS-JOINUP.md`
    (-ize, «anonymization»; versión y etiqueta por rellenar en F6), capturas en inglés de 1920×1080
    (`capturas-ficha/reductor/en/`) y logotipos de la ficha. **F6:** la captura `acerca.png` muestra «Version 1.4.2»;
    regenerar las capturas de los tres idiomas tras subir la versión.
  - Tests: 1.336, solo fallan los 2 previos de `test_copia_md_sen_debuxos`.
- 13/12/2026 — **F6 hecha** (versión 1.5.0 y prueba en Windows):
  - **Versión 1.5.0** (decidida por el usuario): `VERSION`, `conversor.py`, `VERSION_NUM` del `.nsi`, «converted:» del manual en
    inglés, novedades de la ficha (en/es/gl, «versión 1.5.0») y nota de JOINUP del pendrive (versión, fecha y etiqueta
    `msix-v1.5.0`). Capturas de «About» regeneradas en los tres idiomas (las demás solo cambiaban por ruido de render y se
    dejaron como estaban), PDF de los tres manuales regenerados, `acerca.png` de la ficha en inglés (pendrive) regenerada.
  - **Paquetes** (en `build/`, sin versionar): `.exe` de prueba `build/proba/…-PROBA.exe` y árbol `build/msix` (versión
    1.5.0.0). El `.msix` firmado lo genera CI con la etiqueta `msix-v*` (no creada). **Solo en builds de prueba** (`-DPROBA`),
    el instalador admite `/IDIOMA=en|gl|es` para forzar su idioma sin cambiar el de Windows; el `.exe` que se publique no lo lleva.
  - **Error encontrado y corregido en las pruebas:** con la interfaz de Windows en inglés (o francés…) pero formato regional
    es_ES, `_idioma_windows` devolvía «» y se caía a `locale`, así que la app abría en castellano. Ahora un idioma de interfaz
    conocido que no es es/gl da `en` (`idioma.py`; test nuevo en `test_idioma.py`). Los tests unitarios no lo veían porque
    el `locale` del Mac no es es_ES.
  - **Cómo se probó** (por decisión del usuario: VM Parallels «Windows 11», en castellano, idioma simulado; no se cambió el
    idioma de Windows ni se usó el portátil). La VM comparte `Documentos` con el Mac, así que se redirigió temporalmente `Personal`
    (HKCU, carpeta local) para no tocar datos reales; restaurado, y los hashes de `~/Documents/Anonimizador` del Mac iguales
    antes y después. La VM se dejó apagada y con «pause-idle» como estaba; restos de prueba borrados.
  - **Resultados en Windows:**
    - Instalador (`/IDIOMA`), instalación silenciosa: `en` → accesos «Reductor de tokens», «User manual» (→ `docs\en\10-User-manual.pdf`),
      «Uninstall»; `es` → «Manual de uso» (→ `docs\es\…`), «Desinstalar»; `gl` → «Manual de uso» (→ `docs\10-Manual-do-conversor.pdf`),
      «Desinstalar». Los tres con versión de paquete 20261213-… en «Aplicaciones instaladas» (es el comportamiento de siempre).
    - Desinstalar tras instalar en cada idioma (`/S`): carpeta de instalación, clave del registro y carpeta del menú Inicio
      desaparecen; sin accesos huérfanos (los `.lnk` que quedan son de otros programas).
    - Idioma de la app con el idioma de interfaz simulado (`GetUserDefaultUILanguage`) sobre el Python instalado: usuario nuevo
      0409→`en`, 0C0A→`es`, 0456→`gl`, 040C→`en`; con `datos_rexistro` y sin preferencia → `es` (y se guarda `idioma: es`), también
      con interfaz inglesa o gallega; preferencia `gl` con interfaz inglesa → `gl`; `idioma_auto` sigue al sistema, con o sin registro.
      La app instalada arranca (ventana «Reductor de tokens») y crea `preferencias.json` con `idioma_auto`.
    - Anonimizador (instalado en la VM, versión de 25/10) con `"idioma": "en"` en `preferencias.json`: cae a `es` y anonimiza
      bien (nombre, DNI y dirección); no reescribe el fichero.
    - OCR (`runtime\tesseract`, idiomas eng, glg, spa) con un escaneo real en castellano de una página (del pendrive; solo se
      miraron cifras, no el contenido): 421 palabras con `spa+glg` frente a 422 con `spa+glg+eng`, similitud 0,985, mismo
      porcentaje de palabras funcionales castellanas (14,3 % / 14,2 %), mismo tiempo (4,5 s); `pdf.py` elige `spa+glg+eng`.
  - **No probado:** el `.msix` en Windows (no se puede firmar aquí; lo hace CI), el instalador con Windows realmente en inglés
    o gallego (solo simulado con `/IDIOMA`; NSIS decide por el idioma de interfaz, como cualquier instalador MUI2), ni la Store.
    Partner Center y la web de la UE no son accesibles desde estas sesiones (dicho por el usuario el 13/12/2026).
  - Tests en el Mac: 1.337, solo fallan los 2 previos de `test_copia_md_sen_debuxos`.

- **Envío de la 1.5.0 a la Microsoft Store (13/12/2026).** Etiqueta `msix-v1.5.0` sobre `3828e0b`; CI run 49098485122 OK.
  `.msix` firmado de prueba probado en la VM de Windows: instala, arranca en es y en en, el manual en inglés abre y
  desinstala limpio (no se probó la actualización desde 1.4.1). Partner Center, envío 8: paquete
  `Reductor-de-tokens-1.5.0.0-x64.msix` (1.4.2 retirado), fichas en-US (nueva), es-ES y gl-ES completas (es-ES con el bloque
  «ENGLISH»), propiedades, precio (gratis), edades (PEGI 3) y notas de certificación revisadas. Sin grupo de prueba (decisión
  del usuario). En-US lleva 6 palabras clave: el campo no acepta «AI». **Enviado a certificación por el usuario el 13/12/2026.**

## Pendientes tras la 1.5.0 (13/12/2026)
- **Ejemplo `[EDAD]`/`[IDADE]` en `revisar.engadir_texto` (es, gl): cerrado.** El usuario decidió el 13/12/2026 dejarlo
  como está (ahí se puede escribir cualquier texto); en inglés lleva un teléfono. No hay cambio pendiente.
- **Ficha que muestra la Store en Reino Unido, Francia y Alemania: cerrado (24/12/2026).** La 1.5.0 está publicada (apps.microsoft.com
  da como última actualización el 14/12/2026). `hl=fr-FR`, `hl=de-DE` y `hl=en-GB` enseñan ya la ficha en inglés; `hl=es-ES`, la castellana.
- **JOINUP:** cerrado (25/12/2026). La nota de la 1.5.0 no se publicó; lo del inglés va en la de la 1.5.1.
- **Publicación en GitHub:** cerrado (25/12/2026) con la de la 1.5.1, que incluye lo de la 1.5.0.

## Caídas del lector de imágenes (rama `claude/lector-imaxes-caidas-7694cd`, 24/12/2026)

Por qué: Partner Center mostró cierres inesperados del Anonimizador 1.2.2. Lo más probable, **sin confirmar**, es que caiga
`tesseract.exe`. El Anonimizador 1.2.3 (`42b0982`, etiqueta `msix-v1.2.3`) lo gestiona; hacia el 07/01/2027 se comparan los cierres
de las dos versiones. El Reductor llama a Tesseract igual. Modelo: Opus · Esfuerzo: alto.

Plan (una sesión):
1. Motor: `lector_imaxes.py` como único punto que llama a Tesseract (dos intentos, `OcrFallido`, `Vixia`) y `diagnostico.py`.
2. Reductor: `conversor.py` (parar tras 3 documentos seguidos), pantalla y línea de órdenes, textos en es/gl/en, registro de cierres.
3. Comprobar la anonimización de `.csv`, Excel y similares en todas las hojas (pedido por el usuario el 24/12/2026).
4. Paquete: Tesseract de Windows fijado y `msvcp140.dll` junto a `python.exe`. Política de privacidad.
5. Pruebas y batería completa.

**Hecho:** una caída del lector no cierra el programa ni da por bueno un archivo con una imagen sin leer; batería completa; commits locales.

### Hecho (24/12/2026)
- **Dónde se llama a Tesseract:** `pdf.py`, `pdf_estrutura.py` y `ocr_captura.py`; nada por PyMuPDF ni en el código propio del
  Reductor. Ahora solo `lector_imaxes.py`. Antes, si el lector caía al pedir la lista de idiomas, se seguía en inglés sin avisar.
- **Conversión:** dos intentos; si vuelve a caer, ese documento se omite entero (`ocr_fallou`) y no hay `.md`. Tras 3 documentos
  seguidos el lote para (`conversor.LectorParado`; varios archivos sueltos cuentan como un lote). Los `.md` hechos se conservan, el `.md`
  único queda como `.incompleto.md` y los que faltan salen en «Sin convertir». En el Reductor todo el OCR ocurre al leer el
  documento, antes de guardar: no puede fallar después de un resultado correcto.
- **Pantalla y línea de órdenes** (es, gl, en): aviso en color de advertencia, nunca en verde, e informe técnico para copiar (solo si
  falla el lector de imágenes; sin nombres, rutas ni datos). Comprobado en la ventana real del Mac en los tres idiomas.
- **`reductor-peches.log`** en `Documentos\Anonimizador` (solo sin consola, es decir, en Windows): arranque, «saída normal» y, si el
  programa cae, el punto del código. Añadido a la política de privacidad en los tres idiomas. El desinstalador no lo borra:
  `test_rexistro_ubicacion_estable` prohíbe que toque `Documentos`.
- **Paquete:** Tesseract de Windows fijado (5.5.5, los mismos paquetes que el Anonimizador 1.2.3) y `msvcp140.dll` junto a `python.exe`
  (en el paquete anterior faltaba); `montar_msix.py` se niega a montar sin ella. Montados aquí, en una carpeta temporal y con
  las cachés del disco, el árbol MSIX y el `.exe` de prueba. El árbol MSIX sí se ha ejecutado en Windows (ver «Pruebas finales»).
- **Hojas de cálculo** (pedido por el usuario): probado con datos inventados `.xlsx`, `.ods` y `.csv` (coma, punto y coma, UTF-8,
  cp1252, UTF-16), sueltos y en `.zip`: hojas visibles, ocultas y «muy ocultas», sin cabecera, con la tabla desplazada, filas y
  columnas ocultas, comentarios, nombre de la hoja, 1.200 filas en dos hojas, 27 columnas, DNI numérico y dos tablas en una hoja.
  Actúa en todas las hojas y no quedó a la vista ningún nombre, apellido, DNI, teléfono, correo ni IBAN.
  - `.xlsm`, `.xls` y `.tsv` no se admiten: salen en «Sin convertir», no a medias.
  - **Tabla girada: SÍ era una fuga** (primero se anotó aquí, por error, que no lo era). Corregida: ver «Tablas giradas».
- **Tests en el Mac:** batería completa (76 archivos en paralelo, con el Python 3.12 del `.venv` del Anonimizador): 1.366 tests, todos OK y
  ninguno omitido. Los 2 de `test_copia_md_sen_debuxos` que antes fallaban pasan en este entorno (no se ha buscado por qué).
  `test_ner.TestDocumentosMoiLongos` tarda sola unos 4,5 minutos: conviene lanzar `test_ner` por clases.

### Tablas giradas (24/12/2026): fuga corregida
- **Qué pasaba:** con los rótulos en la primera columna y una persona por columna (o fichas «Nombre | Manuel»), «Nombre» se tomaba por la
  cabecera de su propia columna. Lo de la derecha quedaba sin proteger: nombres a la vista, sin aviso de posible fuga, o con el
  código de otra persona. Afecta al Reductor 1.5.0 y al Anonimizador 1.2.3 publicados (comprobado con el motor de los dos).
- **Arreglo:** `taboas_pdf.celas_xiradas`, para `.xlsx`, `.ods`, `.csv`, tablas de PDF con líneas, Word, ODT y tablas en `.txt`/`.md`. Cada
  columna es una persona; el nombre repartido en filas se une y va al registro entero, con su DNI. Las tablas normales no cambian
  (misma salida antes y después en los libros de prueba). Pruebas: `test_taboas_xiradas.py` (17).
- **Límites:** en un `.md` o `.txt` con más texto alrededor, la tabla girada no se reconoce; tampoco en PDF sin líneas ni en escaneos.
  Ahí sigue dependiendo del detector de nombres.
- **Tablas NORMALES de Word y ODT: fuga también corregida** (mismo día). No pasaban por la detección por columnas: con «Nombre |
  Apellidos | DNI» quedaban nombres a la vista sin aviso, y algún DNI con el código de otra persona. `taboas_pdf.celas_por_filas`:
  busca la cabecera (también bajo un título), agrupa las columnas de cada persona y une nombre, apellidos y DNI. Admite dos
  personas por fila, varias en una celda, tablas dentro de tablas, sin cabecera y subtítulos. «Nombre» a secas no basta: decide el
  contenido (una tabla de productos o de municipios sale igual). 8 tablas de personas comparadas antes y después; 10 pruebas más.
- **Medido con 221 tablas reales** del BOE y del DOG, pasadas a Word (10.939 celdas): en 455 se tapa más o igual que antes (nombres
  que quedaban a la vista) y en 159 menos (casi todas, provincias que se tomaban por personas). De ahí salieron más correcciones:
  un nombre como «EL HADRI BENSALEM, SALMINA» (inventado) perdía los apellidos por parecer un cargo; el apellido en la línea siguiente de una celda «Titular»;
  y ya no se tapan cofradías, cooperativas, ríos, «Si», «Descoñecida» ni los rótulos de un formulario en blanco. 4 pruebas más (31).
- **Llevado al Anonimizador:** rama local `fugas-taboas` de su repositorio (sin subir), con pruebas del documento entregado.

### Escaneos girados o del revés (24/12/2026): fuga corregida (`e176330`)
- **Cómo salió:** `test_escaneo_xirado_sen_rotate` fallaba en Windows con el paquete del Reductor. **Qué pasaba:** solo se probaba a enderezar
  la página si se leían menos de 12 letras fiables, y una página del revés da 13-20 entre basura (cientos si tiene mucho texto).
  En el Anonimizador 1.2.3 publicado el PDF salía **sin tapar**; en el Reductor, el `.md` sale con texto sin sentido.
- **Arreglo** (`pdf_estrutura._lectura_abonda`): lo fiable tiene que ser al menos la mitad de lo leído. 14 páginas reales del BOE y del DOG
  giradas 90, 180 y 270 grados: antes se daban por buenas sin enderezar 39 de 42; ahora se leen las 42 igual que derechas. Una página
  girada tarda unas 3 veces más. Las derechas normales, igual que antes.

### Pruebas finales (24/12/2026, código de `e176330`)
- **Mac:** Reductor 1.398, todas bien. Anonimizador 1.578, todas bien (1 omitida, la de siempre).
- **Ubuntu 24.04** (máquina de pruebas) y **Windows 11** (Lenovo, sin instalar, con el Python y el Tesseract del paquete MSIX): batería completa
  con el motor de `e2b6f6b` y, tras el arreglo del giro, otra vez las pruebas de PDF. Ubuntu: solo falla `test_comparar_tapados` (Anonimizador),
  porque allí no hay git; se omiten las 15 que necesitan el corpus.
- **Pruebas adaptadas a Windows** (`1a89265`; Anonimizador, su rama): ya no falla ninguna de las 6 del Reductor ni de las 10 del Anonimizador que
  tropezaban con Windows (rutas, saltos de línea, git, archivo en uso, cuadro de diálogo). `test_lector_caido` se omitía entero allí: ahora corre,
  con un `tesseract.cmd` que sale con `0xC00000FD`. Batería completa en el
  Lenovo: 1.398 del Reductor y 1.578 del Anonimizador, sin ningún fallo; 17 y 18 omitidas (15 por el corpus, que en el Mac sí pasan).
- **`TestDocumentosMoiLongos` en Windows:** pasa, pero tarda 24 minutos (6 en el Mac): es un texto de 1,3 millones de letras.
- **Windows, con documentos inventados:** 6 documentos por programa sin ningún dato a la vista; con un lector de imágenes que falla siempre
  se para tras 3 documentos, conserva lo hecho y da el informe; la ventana real muestra «Conversión parada».

### Instalación real en Windows (24/12/2026, con permiso del usuario)
- Máquina de Parallels (Windows 11 ARM, que ejecuta los programas x64 por emulación), con Documentos desviado y vuelta después a su estado anterior.
  Reductor 1.5.1 y Anonimizador 1.2.4, montados en el Mac; el `.exe`, con la opción de prueba (sin comprimir); el `.msix`, firmado con certificado de prueba.
- **`.exe`:** actualiza desde 1.4.2 / 1.2.2 con el programa abierto (lo cierra), abre, cierra sin procesos sueltos y se desinstala entero.
- **`.msix`:** actualiza desde el 1.4.0 de prueba (Reductor) y desde la 1.2.2 de la Store (Anonimizador), abre y se desinstala.
- El registro cifrado se conserva al actualizar y al desinstalar, y la misma persona mantiene su código.
- **Sin Visual C++** (sus bibliotecas apartadas de Windows): los cuatro abren y leen imágenes, con las suyas propias.
- En cada caso, 7 documentos inventados (tablas de Word y Excel normales y giradas, un escaneo derecho y otro del revés): ningún dato a la vista.
- **Sin probar:** instalarlos en un PC x64 (allí solo se han ejecutado sin instalar), actualizar el Reductor desde la 1.5.0 exacta, y el
  instalador comprimido que se publicaría. En el Lenovo y el MSI no se instaló nada: tienen las copias del usuario, y el MSI bloquea lo que no está firmado.

### Pendiente (decide el usuario)
- **Versión 1.5.1: preparada** (`5ef5e68`): números de versión, novedades en es/gl/en
  (`docs/store/ficha-store-conversor.md`), manuales y capturas. Subida a `main` el 25/12/2026, con el sí del usuario. Etiqueta `msix-v1.5.1` en `46c7056`.
- **Paquete `1.5.1.0` de GitHub** (ejecución `51754150375`), en `~/Documents/anonimizador-xuridico/msix-20261225-reductor-1.5.1/`; el de la
  Store, SHA-256 `08d82218…`. Código idéntico al de la etiqueta. **Instalado en la máquina virtual el 25/12** (con el sí del usuario; se
  volvió a la instantánea) encima de la 1.4.2 y, aparte, de la 1.5.0: abre, cierra, conserva registro y códigos, y no deja datos a la vista en 10 documentos
  inventados, también girados.
  **Actualización desde la 1.5.0 real de la Store:** probada igual, mismo resultado.
- **Enviada a certificación el 25/12/2026 (envío 9), con el sí del usuario:** `Reductor-de-tokens-1.5.1.0-x64.msix`, para todos los usuarios; se
  publica sola al aprobarse. Novedades en-US, es-ES y gl-ES iguales a las del repo; del borrador se quitaron la 1.5.0 y una 1.4.0 antigua.
  El resto de la ficha, precio, propiedades y opciones, sin cambios.
- **Publicada en la Microsoft Store el 25/12/2026** (correo de Partner Center y ficha pública).
- **Publicada en GitHub** (`msix-v1.5.1`, «Latest», con los tres manuales) **y en Joinup** (…/ai-tools/solution/reductor-de-tokens/release/151,
  «Latest release») el 25/12/2026, con el sí del usuario. Textos en `docs/store/textos-joinup-github-1.2.4-1.5.1.md`.
- **Siguiente:** hacia el 07/01/2027, comparar los cierres en Partner Center. Opcional: probar en un PC x64 con el programa instalado.
  Modelo: Sonnet · Esfuerzo: medio.
- **Sin probar con documentos reales** (el usuario no tiene; decidido el 24/12): puede tapar de más en algún caso.
- **Anonimizador 1.2.4:** publicado el 25/12/2026 en la Store (envío 10 de su ficha), GitHub y Joinup.
- **Política de privacidad:** fecha puesta, 25/12/2026, en los tres idiomas.
- **Nombres de las pruebas** tomados de boletines oficiales: cambiados por inventados (25/12/2026), tras cruzarlos con los 1.770 boletines del corpus.
  Los más antiguos siguen en el historial de Git y en los comentarios de los paquetes ya publicados.
- **Límite visto el 25/12:** en una celda «Titular» partida en líneas, un apellido solo en la última línea que no esté en la lista del INE («Teixo») queda a la vista.
- **No presentar el arreglo como solución demostrada** hasta comparar los cierres en Partner Center (hacia el 07/01/2027).
