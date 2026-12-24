# Ficha de la Microsoft Store — Reductor de tokens

Textos para Partner Center (Store ID `9NMM4DRL6FCC`). Es una **aplicación propia**, con su ficha,
su certificación y su clasificación IARC; no se presenta junto a ninguna otra. Idiomas del paquete (desde la versión
con inglés): inglés (`en-US`, el primero, idioma por defecto del paquete), español (España, `es-ES`) y gallego (`gl-ES`),
los tres declarados en `instalador/msix/AppxManifest-conversor.xml`, así que Partner Center pedirá una ficha para cada
uno. Las fichas es-ES y gl-ES solo cambian en las novedades y en «Interfaz en inglés, castellano o gallego» (descripción y una característica; decidido por el usuario el 13/12/2026); la en-US es nueva.

## Qué ficha ve cada usuario (comprobado el 13/12/2026)
- **Lo que dice la documentación de Partner Center:** hace falta al menos una ficha; se recomienda una por idioma del
  paquete, y se pueden añadir idiomas de ficha que no estén en el paquete. Cada idioma se edita por separado (también
  «What's new»). Fuentes: [Add and edit Store listing info](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msix/add-and-edit-store-listing-info)
  y [Import and export Store listings](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msix/import-and-export-store-listings).
- **Lo que no dice:** qué ficha ve quien tiene Windows en un idioma sin ficha (francés, alemán…). No hay ninguna regla
  publicada en esas páginas ni en [Languages in app packages](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msix/app-package-requirements);
  las páginas antiguas que lo podrían explicar dan 404.
- **Lo que se ve hoy:** en https://apps.microsoft.com/detail/9NMM4DRL6FCC?hl=fr-FR&gl=FR (Store en francés, 13/12/2026)
  sale la ficha **en castellano**: con es-ES y gl-ES, el respaldo es la de castellano, que es también el idioma por
  defecto del paquete 1.4.2. Lo probable es que, con en-US como primer idioma del paquete, el respaldo pase a ser la
  ficha en inglés, pero **no está documentado**: comprobarlo con la misma dirección (y con `hl=de-DE&gl=DE`) en cuanto
  se publique.
- **La descripción del MSIX no es la ficha.** La `Description` de `AppxManifest-conversor.xml` es única y está en inglés
  (no hay `resources.pri`), pero la Store enseña la descripción de la ficha de Partner Center. La documentación solo
  dice, del nombre, que el que ve quien instala viene del manifiesto, no de la ficha; de la descripción no dice nada.
  Efecto práctico: ninguno en la Store; como mucho, Windows podría enseñar esa frase en inglés en algún sitio del
  sistema a un usuario en castellano o gallego. No afecta a la ficha ni a la app.

## Antes de enviar
0. La identidad del paquete NO cambia (por dentro sigue siendo «Conversor de archivos para IA»,
   `JosLuisLpezFontn.ConversordearchivosparaIA`); el nombre visible es «Reductor de tokens».
1. Identidad del paquete (*Product identity* de Partner Center), ya en el manifiesto:
   `JosLuisLpezFontn.ConversordearchivosparaIA`, `CN=D4ECC9E2-BE4E-46B0-A68D-EF12B55919C3`,
   «José Luis López Fontán»; PFN `JosLuisLpezFontn.ConversordearchivosparaIA_90j83w49ny88e`.
2. Las URL de abajo (repositorio propio) tienen que abrir y el código fuente de esta versión estar en `main`
   **antes** de distribuir el paquete o enviar la ficha (AGPL-3.0 §6, por PyMuPDF).
3. Compilar el paquete con el workflow «Paquete MSIX (Microsoft Store)» (etiqueta `msix-v1.5.1`) y probar en
   Windows la copia firmada de prueba, actualizando desde la 1.5.0 con un registro ya usado.
4. Subir `Reductor-de-tokens-1.5.1.0-x64.msix` (artefacto `paquete-msix-store`).

## Pricing and availability
- Precio: **Gratis**. Sin compras dentro de la aplicación.
- Mercados: todos (por defecto).
- Visibilidad: pública.

## Properties
- Categoría: **Productividad**. Alternativa: Empresa › Legal y RR. HH. (el programa sirve para
  cualquier documento, pero el modo anonimizado está pensado para despachos).
- URL de la política de privacidad:
  `https://github.com/jllfontan-bot/reductor-de-tokens/blob/main/docs/store/politica-privacidad-conversor.md`
- Condiciones de uso propias del Reductor (es y gl en el mismo archivo; las de la 1.4.0, aprobadas el 29/11/2026):
  `https://github.com/jllfontan-bot/reductor-de-tokens/blob/main/docs/store/condiciones-de-uso-reductor.md`
- Sitio web: https://github.com/jllfontan-bot/reductor-de-tokens
- Contacto de soporte: jllfontan@gmail.com
- La aplicación trata en local los datos personales de los documentos (no los recoge ni los envía): en Partner Center, «Sí» a información personal y la URL de la política. No requiere cuenta; no tiene publicidad.

## Age ratings (cuestionario IARC)
- Categoría: **Aplicación** (no juego).
- Violencia, sexo, lenguaje soez, drogas, apuestas: **No** a todo.
- ¿Los usuarios interactúan o intercambian contenido entre ellos?: **No**.
- ¿Comparte la ubicación del usuario?: **No**.
- ¿Permite compras digitales?: **No**.
- ¿Acceso sin restricciones a internet (navegador web)?: **No**. La aplicación no se conecta a
  internet ni abre ningún puerto; solo el enlace al código fuente de «Acerca de» (y, con la pantalla
  en inglés, el del texto oficial de la EUPL en inglés, en la web de la Comisión Europea) se abre en el
  navegador del sistema, y únicamente si el usuario lo pulsa.
- Resultado esperado: apta para todos los públicos (PEGI 3 / equivalente).

**Logotipos de la ficha** (subir en cada idioma, también en-US): `instalador/msix/logo/Store_ficha_300x300.png` (logotipo 1:1)
y `instalador/msix/logo/Store_destacada_1920x1080.png` (imagen destacada 16:9).

## Store listing (en-US)

Ficha nueva (F5, 13/12/2026). Ortografía británica con -ize, como la app y el manual; el nombre no se traduce.
En Partner Center, en la ficha en-US, «Additional license terms» y «Copyright and trademark info» van en inglés
(abajo); las demás propiedades son las mismas.

**Name:** Reductor de tokens

**Short description** (≤ 270 caracteres):
Converts documents to Markdown (.md) on your own computer, with or without anonymizing (Spanish and Galician
documents only), so an AI uses fewer tokens: PDF (also scanned), Word, LibreOffice, spreadsheets, presentations,
web pages and emails. Offline.

**Description:**
Reductor de tokens converts your documents to Markdown (.md), a format that artificial intelligence tools read well and with fewer tokens. If you give a PDF or a Word file to an AI, it spends tokens and tools converting it, and sometimes reads it badly; with the .md already made, the AI receives just the text, with its headings, lists and tables. Everything happens on your computer: neither the documents nor any data go to the internet.

ANONYMIZATION ONLY FOR DOCUMENTS IN SPANISH AND GALICIAN
Converting to Markdown and the token savings work with documents in any language. Anonymizing does not: it only detects names and ID numbers (“DNI”, the Spanish national ID card, and “NIE”, the Spanish foreigner identification number) in texts written in Spanish and Galician. In English or any other language, names are not detected reliably, so do not rely on it.

WHAT IT CONVERTS
• PDF files with text and scanned PDFs (with OCR), .docx, .odt, .txt and images.
• Spreadsheets (.xlsx, .ods, .csv), presentations (.pptx, .odp), saved web pages (.html) and emails (.eml).
• One file, a whole folder or a .zip, into one .md per document or a single .md for the whole case file.

DESIGNED TO USE FEWER TOKENS
• Removes the headers and footers repeated on every page, joins broken lines and end-of-line hyphens, and marks the headings, including those in PDFs (annexes, chapters, articles).
• Can split long documents into parts of a given size, with a table of contents.
• Estimates the tokens before and after the conversion.
• Each .md has a minimal header with its source and whether it is anonymized or not.

WITH OR WITHOUT ANONYMIZING
• Convert without anonymizing: the .md keeps the personal data and the program says so clearly, because when you give it to an online AI that data leaves the computer.
• Convert and anonymize (documents in Spanish and Galician only): names, “DNI” numbers and other personal data are replaced by codes, and the link between them is kept in an encrypted register on your computer, so a person always gets the same code. The codes and labels are written in Spanish (“PERSONA_000001”, “[TELÉFONO]”). By default you review each document before it is saved. In automatic mode it never stops: each .md says so (reviewed: no), those with possible leaks also carry “possible_leaks” in the header and, at the end, the summary lists the documents with possible leaks, with a “Review” button for each one. Always check every .md before using it: no automatic detection finds everything.
• Spreadsheets (.xlsx, .ods, .csv) can also be converted and anonymized, cell by cell; their hidden sheets, rows and columns then go into the .md, anonymized, and the program warns about the main things that do not go into the .md (charts, images, links…). Presentations, web pages and emails are only converted without anonymizing, until each format has its own leak tests.

EVERYTHING LOCAL, NO OPEN PORTS
No accounts, no advertising, no analytics. The program does not connect to the internet or open any port on the computer: the window calls the program directly, without a server. Text recognition and everything else it needs are included in the package.

Interface in English, Spanish or Galician. Free software with a dual licence, at your option: EUPL v1.2 or AGPL-3.0, with the source code published. It is provided without warranty: always check the result before using it.

Developed with the help of Claude, Anthropic’s artificial intelligence. The program is not affiliated with Anthropic. Claude and Anthropic are trademarks of Anthropic, PBC.

**What’s new in this version (version 1.5.1):**
Important fix when anonymizing. In Word and ODT tables, and in tables with the labels in the first column and one person per column, some names could be left visible or be given another person’s code; now each person’s first name, surnames and ID number are kept together, whether they are in rows or in columns. If you anonymized documents with tables like these, convert them again and check them. Pages scanned sideways or upside down could come out as meaningless text; they are now turned before being read. Also, more stable reading of images, scans and screenshots: if the image reader (Tesseract) fails, the program tries a second time; if it fails again, it does not save the .md for that document and shows a code. In a folder or a .zip, it stops after 3 documents in a row with that failure and keeps what was already done. “Copy report” copies a technical summary with no file names or data: the program does not send it. Always check the result: no automatic detection finds everything.

**What was new in version 1.5.0:**
Reductor de tokens is now available in English: the interface, the user manual and the installer. If you already use the app in Spanish or Galician, it stays in your language. On a new installation it follows the Windows language: Spanish or Galician if Windows uses one of them, English otherwise; you can change it at any time at the top of the window. Converting to Markdown and the token savings work with documents in any language, but anonymization only detects personal data in documents in Spanish and Galician. Text recognition (OCR) now also reads English, and English page counters such as “Page 3 of 10” are removed. Always check the result: no automatic detection finds everything.

**Product features** (hasta 20, una por línea):
- Converts to Markdown (.md) on your computer: nothing goes to the internet
- PDF (also scanned), .docx, .odt, .txt and images
- Spreadsheets, presentations, web pages and emails (.eml)
- Whole folders and .zip files, with one .md per document or a single one
- Removes repeated headers and footers and joins broken lines
- Headings in PDFs too: annexes, chapters and articles
- Splits long documents and estimates tokens
- Without anonymizing, large sheets go to a separate .csv, with the column names in the .md
- Anonymization only for documents in Spanish and Galician
- Anonymized mode: names, “DNI” numbers and other data become codes
- Encrypted register on your computer: each person always gets the same code
- Review of each document by default, or automatic mode
- Clear warnings in the mode without anonymizing
- No server and no open ports
- Interface in English, Spanish and Galician
- Free software (EUPL-1.2 or AGPL-3.0). No accounts, advertising or data collection
- Developed with the help of Claude, Anthropic’s AI (not affiliated with Anthropic)

**Keywords** (hasta 7): markdown, PDF converter, AI, tokens, anonymize, legal documents, artificial intelligence
(sin «Claude», como en es y gl)

**Screenshots:** las mismas 6 que en es y gl, con la pantalla en inglés (los documentos de ejemplo están en
castellano, porque anonimizar solo funciona en castellano y gallego). Se generan con
`CAPTURAS_STORE=<cartafol> python docs/fonte/capturar_pantallas_conversor.py en`. Pies de foto:
- `acerca.png`: About: dual licence (EUPL v1.2 or AGPL-3.0), source code and no affiliation with Anthropic
- `inicio.png`: Choose files, folders or a .zip and convert them to Markdown on your computer
- `progreso.png`: Progress of a batch conversion, step by step
- `resultado_anonimizado.png`: Anonymized result (documents in Spanish and Galician): names replaced by codes
- `resultado.png`: Result: one .md per document, with warnings and the token estimate
- `revision.png`: Review before saving: untick what is not a person and add what was missed

**Copyright and trademark info:** © 2026 José Luis López Fontán. Dual licence EUPL-1.2 or AGPL-3.0. Data: INE (CC BY 4.0) and Nomenclátor de Galicia, Xunta de Galicia (CC BY-SA 4.0).

**Additional license terms:** European Union Public Licence (EUPL) v1.2 — https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12 — or GNU Affero General Public License v3.0 — https://www.gnu.org/licenses/agpl-3.0.html, at the user’s option; because of its components, the package is distributed under the AGPL-3.0. Terms of use (English courtesy translation; the Spanish version prevails): https://github.com/jllfontan-bot/reductor-de-tokens/blob/main/docs/store/condiciones-de-uso-reductor.md#terms-of-use--reductor-de-tokens

## Store listing (es-ES)

**Nombre:** Reductor de tokens

**Descripción corta** (≤ 270 caracteres):
Convierte documentos a Markdown (.md) en tu propio ordenador, con o sin anonimizar, para pasárselos
a una IA gastando menos tokens: PDF (también escaneados), Word, LibreOffice, hojas de cálculo,
presentaciones, páginas web y correos. Sin internet.

**Descripción** (castellano y, debajo, la descripción en inglés de la ficha en-US, para quien vea esta ficha desde otro país; la Store solo admite texto plano, sin columnas; decidido por el usuario el 13/12/2026; si se cambia la descripción en-US, copiarla también aquí):
Reductor de tokens pasa tus documentos a Markdown (.md), un formato que las inteligencias artificiales leen bien y con menos tokens. Si le das un PDF o un Word a una IA, gasta tokens y herramientas en convertirlo, y a veces lo lee mal; con el .md ya hecho, la IA recibe solo el texto, con sus títulos, listas y tablas. Todo se hace en tu ordenador: ni los documentos ni ningún dato salen a internet.

QUÉ CONVIERTE
• PDF con texto y escaneados (con OCR), .docx, .odt, .txt e imágenes.
• Hojas de cálculo (.xlsx, .ods, .csv), presentaciones (.pptx, .odp), páginas web guardadas (.html) y correos (.eml).
• Un archivo, una carpeta entera o un .zip, en un .md por documento o en un solo .md para todo el expediente.

PENSADO PARA GASTAR MENOS TOKENS
• Quita las cabeceras y pies de página que se repiten en cada hoja, une las líneas cortadas y los guiones de final de línea, y marca los títulos, también los de los PDF (anexos, capítulos, artículos).
• Puede trocear los documentos largos en partes de un tamaño dado, con un índice.
• Estima los tokens antes y después de la conversión.
• Cada .md lleva una cabecera mínima con el origen y si está anonimizado o no.

CON O SIN ANONIMIZAR
• Convertir sin anonimizar: el .md conserva los datos personales y el programa lo avisa con claridad, porque al pasarlo a una IA en línea esos datos salen del equipo.
• Convertir anonimizando: los nombres, DNI y demás datos personales pasan a códigos, y la correspondencia queda en un registro cifrado en tu ordenador, de modo que una persona recibe siempre el mismo código. Por defecto revisas cada documento antes de guardarlo. En modo automático no se detiene: cada .md lo indica (revisado: no), los que tienen posibles fugas llevan además «posibles_fugas» en la cabecera y, al terminar, el resumen lista los documentos con posibles fugas, con un botón «Revisar» para cada uno. Revisa siempre todos los .md antes de usarlos: ninguna detección automática lo encuentra todo.
• Las hojas de cálculo (.xlsx, .ods, .csv) también se convierten anonimizando, celda a celda; sus hojas, filas y columnas ocultas van entonces al .md, anonimizadas, y el programa avisa de lo principal que no pasa al .md (gráficos, imágenes, enlaces…). Las presentaciones, páginas web y correos solo se convierten sin anonimizar, hasta que cada formato tenga sus propias pruebas de fugas.

TODO EN LOCAL, SIN PUERTOS ABIERTOS
No hay cuentas, ni publicidad, ni analítica. El programa no se conecta a internet ni abre ningún puerto en el ordenador: la ventana llama directamente al programa, sin servidor. El reconocimiento de texto y todo lo necesario van dentro del paquete.

Interfaz en inglés, castellano o gallego. Software libre con doble licencia, a tu elección: EUPL v1.2 o AGPL-3.0, con el código fuente publicado. Se distribuye sin garantía: revisa siempre el resultado antes de usarlo.

Desarrollado con la ayuda de Claude, la inteligencia artificial de Anthropic. El programa no está afiliado a Anthropic. Claude y Anthropic son marcas de Anthropic, PBC.

———

ENGLISH

Reductor de tokens converts your documents to Markdown (.md), a format that artificial intelligence tools read well and with fewer tokens. If you give a PDF or a Word file to an AI, it spends tokens and tools converting it, and sometimes reads it badly; with the .md already made, the AI receives just the text, with its headings, lists and tables. Everything happens on your computer: neither the documents nor any data go to the internet.

ANONYMIZATION ONLY FOR DOCUMENTS IN SPANISH AND GALICIAN
Converting to Markdown and the token savings work with documents in any language. Anonymizing does not: it only detects names and ID numbers (“DNI”, the Spanish national ID card, and “NIE”, the Spanish foreigner identification number) in texts written in Spanish and Galician. In English or any other language, names are not detected reliably, so do not rely on it.

WHAT IT CONVERTS
• PDF files with text and scanned PDFs (with OCR), .docx, .odt, .txt and images.
• Spreadsheets (.xlsx, .ods, .csv), presentations (.pptx, .odp), saved web pages (.html) and emails (.eml).
• One file, a whole folder or a .zip, into one .md per document or a single .md for the whole case file.

DESIGNED TO USE FEWER TOKENS
• Removes the headers and footers repeated on every page, joins broken lines and end-of-line hyphens, and marks the headings, including those in PDFs (annexes, chapters, articles).
• Can split long documents into parts of a given size, with a table of contents.
• Estimates the tokens before and after the conversion.
• Each .md has a minimal header with its source and whether it is anonymized or not.

WITH OR WITHOUT ANONYMIZING
• Convert without anonymizing: the .md keeps the personal data and the program says so clearly, because when you give it to an online AI that data leaves the computer.
• Convert and anonymize (documents in Spanish and Galician only): names, “DNI” numbers and other personal data are replaced by codes, and the link between them is kept in an encrypted register on your computer, so a person always gets the same code. The codes and labels are written in Spanish (“PERSONA_000001”, “[TELÉFONO]”). By default you review each document before it is saved. In automatic mode it never stops: each .md says so (reviewed: no), those with possible leaks also carry “possible_leaks” in the header and, at the end, the summary lists the documents with possible leaks, with a “Review” button for each one. Always check every .md before using it: no automatic detection finds everything.
• Spreadsheets (.xlsx, .ods, .csv) can also be converted and anonymized, cell by cell; their hidden sheets, rows and columns then go into the .md, anonymized, and the program warns about the main things that do not go into the .md (charts, images, links…). Presentations, web pages and emails are only converted without anonymizing, until each format has its own leak tests.

EVERYTHING LOCAL, NO OPEN PORTS
No accounts, no advertising, no analytics. The program does not connect to the internet or open any port on the computer: the window calls the program directly, without a server. Text recognition and everything else it needs are included in the package.

Interface in English, Spanish or Galician. Free software with a dual licence, at your option: EUPL v1.2 or AGPL-3.0, with the source code published. It is provided without warranty: always check the result before using it.

Developed with the help of Claude, Anthropic’s artificial intelligence. The program is not affiliated with Anthropic. Claude and Anthropic are trademarks of Anthropic, PBC.

**Novedades de la versión 1.5.1:**
Corrección importante al anonimizar. En las tablas de Word y ODT, y en las tablas con los rótulos en la primera columna y una persona en cada columna, algún nombre podía quedar a la vista o llevar el código de otra persona; ahora se une el nombre, los apellidos y el DNI de cada persona, estén en filas o en columnas. Si anonimizaste documentos con tablas así, vuelve a convertirlos y revísalos. Las páginas escaneadas de lado o del revés podían salir con texto sin sentido; ahora se enderezan antes de leerlas. Además, más estabilidad al leer imágenes, escaneos y capturas: si el lector de imágenes (Tesseract) falla, el programa lo intenta una segunda vez; si vuelve a fallar, no guarda el .md de ese documento y lo avisa con un código. En una carpeta o un .zip, se para tras 3 documentos seguidos con ese fallo y conserva lo que ya estaba hecho. «Copiar informe» copia un resumen técnico sin nombres de archivo ni datos: el programa no lo envía. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

**Novedades de la versión 1.5.0:**
Ahora también en inglés: la pantalla, el manual de uso y el instalador. Si usas la app en castellano o gallego, no cambia nada: sigue en tu idioma. Si la instalas de nuevo con Windows en otro idioma, se abre en inglés, y puedes cambiar el idioma cuando quieras en la parte de arriba de la ventana. Anonimizar sigue siendo solo para documentos en castellano y gallego. El reconocimiento de texto (OCR) lee ahora también el inglés. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

**Novedades de la versión 1.4.2:**
Mejoras al anonimizar: en las tablas guardadas como texto o en .csv, y en las hojas de cálculo sin una cabecera reconocida, apellidos, nombres y DNI repartidos en columnas podían quedar a la vista; ahora esas columnas se detectan por la cabecera o por su contenido (sin una cabecera útil, con ayuda de las listas de nombres del INE). En las capturas de pantalla y otras imágenes digitales, solas o dentro de un PDF, podían quedar nombres sin anonimizar; ahora se leen con varias pasadas, que además leen mejor el texto también si conviertes sin anonimizar. Las fotos y los escaneos se leen como antes. Una captura tarda bastante más en convertirse. Si anonimizaste archivos de ese tipo con una versión anterior, vuelve a convertirlos. Además, icono y logotipo nuevos. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

**Novedades de la versión 1.4.1:**
Corrección importante en PDF: en los documentos cuyas letras están dibujadas como trazos (por ejemplo, algunos certificados, diplomas o documentos de diseño) y que además tienen algo de texto normal, parte del contenido podía faltar en el .md sin ningún aviso. Ahora ese texto se lee con reconocimiento de texto (OCR) y, si conviertes anonimizando, se anonimiza como el resto. Si convertiste archivos PDF de ese tipo con una versión anterior, vuelve a convertirlos. El reconocimiento de texto puede no leer algunos rótulos o titulares: revisa siempre el resultado, ninguna detección automática lo encuentra todo.

**Novedades de la versión 1.4.0:**
El código fuente, la política de privacidad y las condiciones de uso están ahora en un repositorio propio (enlace en «Acerca de»). En las hojas de cálculo, el texto que no se ve (por ejemplo, letra del color del fondo o celdas tapadas) cuenta ahora como contenido oculto: sin anonimizar queda fuera del .md y, anonimizando, se incluye y el programa avisa. Un archivo .pdf que no es un PDF ya no cierra el programa. En castellano, los errores del registro ya no aparecen en gallego. Las personas ya registradas conservan su código. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

**Novedades de la versión 1.3.0:**
Las hojas de cálculo (.xlsx, .ods, .csv) ahora también se convierten anonimizando, celda a celda. Sus hojas, filas y columnas ocultas van entonces al .md, anonimizadas, y el programa avisa de lo principal que no pasa al .md (gráficos, imágenes, enlaces…). Al anonimizar, una hoja grande va entera al .md, sin .csv aparte. En el modo anonimizado también se tapa el nombre de usuario en las rutas de archivo (C:\Users\…). Las notas al pie y finales, los cuadros de texto y los controles de contenido de los .docx, que antes no pasaban al .md, ahora sí pasan (al anonimizar, anonimizados). Revisa siempre el resultado: ninguna detección automática lo encuentra todo.
**Características del producto** (hasta 20, una por línea):
- Convierte a Markdown (.md) en tu ordenador: nada sale a internet
- PDF (también escaneados), .docx, .odt, .txt e imágenes
- Hojas de cálculo, presentaciones, páginas web y correos (.eml)
- Carpetas enteras y .zip, con un .md por documento o uno solo
- Quita cabeceras y pies repetidos y une las líneas cortadas
- Títulos también en los PDF: anexos, capítulos y artículos
- Troceado de documentos largos y estimación de tokens
- Sin anonimizar, hojas grandes a un .csv aparte, con los nombres de las columnas en el .md
- Modo anonimizado: nombres, DNI y demás datos pasan a códigos
- Registro cifrado en tu ordenador: cada persona, siempre el mismo código
- Revisión de cada documento por defecto, o automático
- Avisos claros en el modo sin anonimizar
- Sin servidor ni puertos abiertos
- Interfaz en inglés, castellano y gallego
- Software libre (EUPL-1.2 o AGPL-3.0). Sin cuentas, publicidad ni recogida de datos
- Desarrollado con la ayuda de Claude, la IA de Anthropic (sin afiliación a Anthropic)

**Palabras clave** (hasta 7): markdown, convertir PDF, IA, tokens, anonimizar, documentos jurídicos, inteligencia artificial
(sin «Claude»: una marca ajena como palabra clave puede chocar con las normas de la Store)

**Capturas:** 6 por idioma, de 1920×1080, con datos inventados, con pie de foto: «Acerca de», inicio,
progreso, resultado anonimizado, resultado y revisión. Se generan con
`CAPTURAS_STORE=<cartafol> .venv/bin/python docs/fonte/capturar_pantallas_conversor.py es|gl|en`.

**Información de copyright:** © 2026 José Luis López Fontán. Doble licencia EUPL-1.2 o AGPL-3.0. Datos: INE (CC BY 4.0) y Nomenclátor de Galicia de la Xunta de Galicia (CC BY-SA 4.0).

**Términos de licencia adicionales:** Licencia Pública de la Unión Europea (EUPL) v1.2 — https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12 — o GNU Affero General Public License v3.0 — https://www.gnu.org/licenses/agpl-3.0.html, a elección del usuario; el paquete, por sus componentes, se distribuye con la AGPL-3.0. Condiciones de uso: https://github.com/jllfontan-bot/reductor-de-tokens/blob/main/docs/store/condiciones-de-uso-reductor.md

## Store listing (gl-ES)

**Nome:** Reductor de tokens

(O nome é igual en galego e en castelán e debe coincidir co `DisplayName` do manifesto, que é único para os
dous idiomas.)

**Descrición curta** (≤ 270 caracteres):
Converte documentos a Markdown (.md) no teu propio ordenador, con ou sen anonimizar, para pasarllos
a unha IA gastando menos tokens: PDF (tamén escaneados), Word, LibreOffice, follas de cálculo,
presentacións, páxinas web e correos. Sen internet.

**Descrición:**
Reductor de tokens pasa os teus documentos a Markdown (.md), un formato que as intelixencias artificiais len ben e con menos tokens. Se lle dás un PDF ou un Word a unha IA, gasta tokens e ferramentas en convertelo, e ás veces leo mal; co .md xa feito, a IA recibe só o texto, cos seus títulos, listas e táboas. Todo se fai no teu ordenador: nin os documentos nin ningún dato saen a internet.

QUE CONVERTE
• PDF con texto e escaneados (con OCR), .docx, .odt, .txt e imaxes.
• Follas de cálculo (.xlsx, .ods, .csv), presentacións (.pptx, .odp), páxinas web gardadas (.html) e correos (.eml).
• Un ficheiro, un cartafol enteiro ou un .zip, nun .md por documento ou nun só .md para todo o expediente.

PENSADO PARA GASTAR MENOS TOKENS
• Quita as cabeceiras e pés de páxina que se repiten en cada folla, une as liñas cortadas e os guións de final de liña, e marca os títulos, tamén os dos PDF (anexos, capítulos, artigos).
• Pode trocear os documentos longos en partes dun tamaño dado, cun índice.
• Estima os tokens antes e despois da conversión.
• Cada .md leva unha cabeceira mínima coa orixe e se está anonimizado ou non.

CON OU SEN ANONIMIZAR
• Converter sen anonimizar: o .md conserva os datos persoais e o programa avísao con claridade, porque ao pasalo a unha IA en liña eses datos saen do equipo.
• Converter anonimizando: os nomes, DNI e demais datos persoais pasan a códigos, e a correspondencia queda nun rexistro cifrado no teu ordenador, de modo que unha persoa recibe sempre o mesmo código. Por defecto revisas cada documento antes de gardalo. En modo automático non se detén: cada .md indícao (revisado: non), os que teñen posibles fugas levan ademais «posibles_fugas» na cabeceira e, ao rematar, o resumo lista os documentos con posibles fugas, cun botón «Revisar» para cada un. Revisa sempre todos os .md antes de usalos: ningunha detección automática o atopa todo.
• As follas de cálculo (.xlsx, .ods, .csv) tamén se converten anonimizando, cela a cela; as súas follas, filas e columnas agochadas van entón ao .md, anonimizadas, e o programa avisa do principal que non pasa ao .md (gráficos, imaxes, ligazóns…). As presentacións, páxinas web e correos só se converten sen anonimizar, ata que cada formato teña as súas propias probas de fugas.

TODO EN LOCAL, SEN PORTOS ABERTOS
Non hai contas, nin publicidade, nin analítica. O programa non se conecta a internet nin abre ningún porto no ordenador: a xanela chama directamente ao programa, sen servidor. O recoñecemento de texto e todo o necesario van dentro do paquete.

Interface en inglés, castelán ou galego. Software libre con dobre licenza, á túa escolla: EUPL v1.2 ou AGPL-3.0, co código fonte publicado. Distribúese sen garantía: revisa sempre o resultado antes de usalo.

Desenvolvido coa axuda de Claude, a intelixencia artificial de Anthropic. O programa non está afiliado a Anthropic. Claude e Anthropic son marcas de Anthropic, PBC.

**Novidades da versión 1.5.1:**
Corrección importante ao anonimizar. Nas táboas de Word e ODT, e nas táboas cos rótulos na primeira columna e unha persoa en cada columna, algún nome podía quedar á vista ou levar o código doutra persoa; agora únense o nome, os apelidos e o DNI de cada persoa, estean en filas ou en columnas. Se anonimizaches documentos con táboas así, volve convertelos e revísaos. As páxinas escaneadas de lado ou do revés podían saír con texto sen sentido; agora endereítanse antes de lelas. Ademais, máis estabilidade ao ler imaxes, escaneos e capturas: se o lector de imaxes (Tesseract) falla, o programa téntao unha segunda vez; se volve fallar, non garda o .md dese documento e avísao cun código. Nun cartafol ou nun .zip, para tras 3 documentos seguidos con ese fallo e conserva o que xa estaba feito. «Copiar informe» copia un resumo técnico sen nomes de ficheiro nin datos: o programa non o envía. Revisa sempre o resultado: ningunha detección automática o atopa todo.

**Novidades da versión 1.5.0:**
Agora tamén en inglés: a pantalla, o manual de uso e o instalador. Se usas a app en galego ou castelán, non cambia nada: segue no teu idioma. Se a instalas de novo con Windows noutro idioma, ábrese en inglés, e podes cambiar o idioma cando queiras na parte de arriba da xanela. Anonimizar segue sendo só para documentos en galego e castelán. O recoñecemento de texto (OCR) le agora tamén o inglés. Revisa sempre o resultado: ningunha detección automática o atopa todo.

**Novidades da versión 1.4.2:**
Melloras ao anonimizar: nas táboas gardadas como texto ou en .csv, e nas follas de cálculo sen unha cabeceira recoñecida, apelidos, nomes e DNI repartidos en columnas podían quedar á vista; agora esas columnas detéctanse pola cabeceira ou polo seu contido (sen unha cabeceira útil, coa axuda das listas de nomes do INE). Nas capturas de pantalla e outras imaxes dixitais, soas ou dentro dun PDF, podían quedar nomes sen anonimizar; agora lense con varias pasadas, que ademais len mellor o texto tamén se convertes sen anonimizar. As fotos e os escaneos lense coma antes. Unha captura tarda bastante máis en converterse. Se anonimizaches ficheiros dese tipo cunha versión anterior, volve convertelos. Ademais, icona e logotipo novos. Revisa sempre o resultado: ningunha detección automática o atopa todo.

**Novidades da versión 1.4.1:**
Corrección importante en PDF: nos documentos coas letras debuxadas como trazos (por exemplo, algúns certificados, diplomas ou documentos de deseño) e que ademais teñen algo de texto normal, parte do contido podía faltar no .md sen ningún aviso. Agora ese texto lese con recoñecemento de texto (OCR) e, se convertes anonimizando, anonimízase coma o resto. Se converteches ficheiros PDF dese tipo cunha versión anterior, volve convertelos. O recoñecemento de texto pode non ler algúns rótulos ou titulares: revisa sempre o resultado, ningunha detección automática o atopa todo.

**Novidades da versión 1.4.0:**
O código fonte, a política de privacidade e as condicións de uso están agora nun repositorio propio (ligazón en «Acerca de»). Nas follas de cálculo, o texto que non se ve (por exemplo, letra da cor do fondo ou celas tapadas) conta agora como contido agochado: sen anonimizar queda fóra do .md e, anonimizando, inclúese e o programa avisa. Un ficheiro .pdf que non é un PDF xa non pecha o programa. En castelán, os erros do rexistro xa non aparecen en galego. As persoas xa rexistradas conservan o seu código. Revisa sempre o resultado: ningunha detección automática o atopa todo.

**Novidades da versión 1.3.0:**
As follas de cálculo (.xlsx, .ods, .csv) agora tamén se converten anonimizando, cela a cela. As súas follas, filas e columnas agochadas van entón ao .md, anonimizadas, e o programa avisa do principal que non pasa ao .md (gráficos, imaxes, ligazóns…). Ao anonimizar, unha folla grande vai enteira ao .md, sen .csv á parte. No modo anonimizado tamén se tapa o nome de usuario nas rutas de ficheiro (C:\Users\…). As notas ao pé e finais, os cadros de texto e os controis de contido dos .docx, que antes non pasaban ao .md, agora si pasan (ao anonimizar, anonimizados). Revisa sempre o resultado: ningunha detección automática o atopa todo.
**Características do produto** (ata 20, unha por liña):
- Converte a Markdown (.md) no teu ordenador: nada sae a internet
- PDF (tamén escaneados), .docx, .odt, .txt e imaxes
- Follas de cálculo, presentacións, páxinas web e correos (.eml)
- Cartafoles enteiros e .zip, cun .md por documento ou un só
- Quita cabeceiras e pés repetidos e une as liñas cortadas
- Títulos tamén nos PDF: anexos, capítulos e artigos
- Troceado de documentos longos e estimación de tokens
- Sen anonimizar, follas grandes a un .csv á parte, cos nomes das columnas no .md
- Modo anonimizado: nomes, DNI e demais datos pasan a códigos
- Rexistro cifrado no teu ordenador: cada persoa, sempre o mesmo código
- Revisión de cada documento por defecto, ou automático
- Avisos claros no modo sen anonimizar
- Sen servidor nin portos abertos
- Interface en inglés, castelán e galego
- Software libre (EUPL-1.2 ou AGPL-3.0). Sen contas, publicidade nin recollida de datos
- Desenvolvido coa axuda de Claude, a IA de Anthropic (sen afiliación a Anthropic)

**Palabras clave** (ata 7): markdown, converter PDF, IA, tokens, anonimizar, documentos xurídicos, intelixencia artificial

**Información de copyright** e **termos de licenza adicionais:** os mesmos ca na ficha en castelán.
