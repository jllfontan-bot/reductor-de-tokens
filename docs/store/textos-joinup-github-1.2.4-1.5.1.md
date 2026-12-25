# Textos para Joinup y GitHub: Anonimizador 1.2.4 y Reductor 1.5.1

Preparados el 25/12/2026 y aprobados por José Luis el mismo día. **Anonimizador 1.2.4: publicado en GitHub y Joinup el 25/12/2026. Reductor 1.5.1: sin publicar.** Publicar cada uno solo cuando su versión esté en la Microsoft Store y con el sí de José Luis.
Antes, cambiar `DD/MM/2026` por el día en que salga en la Store.

# 1. Joinup

Entra José Luis en EU Login. Nombre sin número de versión; no se toca la ficha de la solución.

## Anonimizador jurídico 1.2.4
Alta: <https://interoperable-europe.ec.europa.eu/collection/it-ai-justice-toolbox/solution/anonimizador-juridico/release/add>
Nombre: `Anonimizador jurídico` · Versión: `1.2.4` · «Authored on»: 25/12/2026

> Important fix. In scanned PDF files and in photos or images of documents, a page that was sideways or upside down could be saved with nothing covered and without any warning. Pages are now straightened before being read, which takes longer.
>
> In Word and ODT tables, and in tables with the labels in the first column and one person per column (also in spreadsheets, .csv and PDF files), some names or ID numbers could remain visible or be given another person’s code. Each person’s first name, surnames and ID number are now kept together, whether they are in rows or in columns.
>
> If you anonymised rotated scans or documents with tables like these with an earlier version, review them or anonymise them again from the original.
>
> In tables, fewer words that are not people are covered, such as fishermen’s guilds, cooperatives or form labels.
>
> Known limits: some names may be missed in PDF tables without lines, in scanned tables, and in rotated tables inside a .txt or .md file with other text. Always review the result: no automatic detection finds everything.
>
> Microsoft Store: https://apps.microsoft.com/detail/9PK1J429MNN5
>
> Source code (tag msix-v1.2.4): https://github.com/jllfontan-bot/anonimizador-juridico/tree/msix-v1.2.4

## Reductor de tokens 1.5.1
Ficha: <https://interoperable-europe.ec.europa.eu/collection/ai-tools/solution/reductor-de-tokens>
Nombre: `Reductor de tokens` · Versión: `1.5.1` · «Authored on»: 25/12/2026 · Palabras clave: `Markdown`, `anonymization`, `English`
La última en Joinup es la 1.4.2: la nota aprobada de la 1.5.0 no se publicó, así que esta incluye también lo del inglés.

> Important fix when anonymizing. In Word and ODT tables, and in tables with the labels in the first column and one person per column, some names could be left visible or be given another person’s code. Each person’s first name, surnames and ID number are now kept together, whether they are in rows or in columns. If you anonymized documents with tables like these, convert them again and check them.
>
> Pages scanned sideways or upside down could come out as meaningless text. They are now turned before being read.
>
> More stable reading of images, scans and screenshots. If the image reader (Tesseract) fails, the program tries a second time. If it fails again, it does not save the .md for that document and shows a code. In a folder or a .zip, it stops after three documents in a row with that failure and keeps what was already done. “Copy report” copies a technical summary with no file names or data: the program does not send it.
>
> Since version 1.5.0, the interface, the user manual and the installer are also available in English, as well as in Spanish and Galician. Converting to Markdown works with documents in any language, but anonymization only detects personal data in documents written in Spanish and Galician. Text recognition (OCR) now also reads English. The privacy policy and the terms of use include a courtesy translation into English (the Spanish version prevails).
>
> Always check the result: no automatic detection finds everything.
>
> Microsoft Store: https://apps.microsoft.com/detail/9NMM4DRL6FCC
>
> Source code (tag msix-v1.5.1): https://github.com/jllfontan-bot/reductor-de-tokens/tree/msix-v1.5.1

# 2. GitHub

## Anonimizador jurídico 1.2.4
Etiqueta `msix-v1.2.4`, marcada como «Latest». Incluye lo de la 1.2.3, que no tuvo publicación en GitHub. Sin archivos adjuntos, como la 1.2.2.

~~~markdown
## Novedades

Corrección importante. En PDF escaneados y en fotos o imágenes de documentos, una página de lado o del revés podía guardarse sin tapar nada y sin avisar; ahora se endereza antes de leerla (tarda más). En las tablas de Word y ODT, y en las tablas con los rótulos en la primera columna y una persona en cada columna (también en hojas de cálculo, .csv y PDF), algún nombre o DNI podía quedar a la vista o llevar el código de otra persona; ahora se unen el nombre, los apellidos y el DNI de cada persona, estén en filas o en columnas. Si anonimizaste escaneos girados o documentos con tablas así con una versión anterior, revísalos o anonimízalos de nuevo a partir del original. En las tablas también se tapan menos palabras que no son personas, como cofradías, cooperativas o rótulos de formulario. Límites: en las tablas de un PDF sin líneas, en las escaneadas y en las giradas dentro de un .txt o .md con más texto puede escaparse algún nombre. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

**De la versión 1.2.3:** Más estabilidad al leer imágenes, escaneos y capturas. Si el lector de imágenes (Tesseract) falla, el programa lo intenta una segunda vez; si vuelve a fallar, no guarda el resultado de ese archivo y lo avisa con un código, para no arriesgar que quede algo sin tapar. En una carpeta o un .zip, se para tras 3 documentos seguidos con ese fallo, en lugar de repetirlo en todos los demás; los archivos ya hechos se conservan, pero un .zip a medias no se crea. Cuando algo falla, el botón «Copiar informe» copia un resumen técnico sin nombres de archivo ni datos de los documentos: el programa no lo envía, lo mandas tú si quieres ayuda. Además, el programa lleva dentro un componente de Visual C++ que antes tomaba de Windows. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

## Novidades

Corrección importante. En PDF escaneados e en fotos ou imaxes de documentos, unha páxina de lado ou do revés podía gardarse sen tapar nada e sen avisar; agora endereítase antes de lela (tarda máis). Nas táboas de Word e ODT, e nas táboas cos rótulos na primeira columna e unha persoa en cada columna (tamén en follas de cálculo, .csv e PDF), algún nome ou DNI podía quedar á vista ou levar o código doutra persoa; agora únense o nome, os apelidos e o DNI de cada persoa, estean en filas ou en columnas. Se anonimizaches escaneos xirados ou documentos con táboas así cunha versión anterior, revísaos ou anonimízaos de novo a partir do orixinal. Nas táboas tamén se tapan menos palabras que non son persoas, como confrarías, cooperativas ou rótulos de formulario. Límites: nas táboas dun PDF sen liñas, nas escaneadas e nas xiradas dentro dun .txt ou .md con máis texto pode escaparse algún nome. Revisa sempre o resultado: ningunha detección automática o atopa todo.

**Da versión 1.2.3:** Máis estabilidade ao ler imaxes, escaneos e capturas. Se o lector de imaxes (Tesseract) falla, o programa téntao unha segunda vez; se volve fallar, non garda o resultado dese ficheiro e avísao cun código, para non arriscar que quede algo sen tapar. Nun cartafol ou nun .zip, para tras 3 documentos seguidos con ese fallo, no canto de repetilo en todos os demais; os ficheiros xa feitos consérvanse, pero un .zip a medias non se crea. Cando algo falla, o botón «Copiar informe» copia un resumo técnico sen nomes de ficheiro nin datos dos documentos: o programa non o envía, mándalo ti se queres axuda. Ademais, o programa leva dentro un compoñente de Visual C++ que antes tomaba de Windows. Revisa sempre o resultado: ningunha detección automática o atopa todo.

Paquete MSIX 1.2.4.0, publicado en la Microsoft Store el 25/12/2026: https://apps.microsoft.com/detail/9PK1J429MNN5. Con Smart App Control activado, usa la versión de la Store.

Doble licencia EUPL-1.2 o AGPL-3.0. Se distribuye sin garantía.
~~~

## Reductor de tokens 1.5.1
Etiqueta `msix-v1.5.1`, marcada como «Latest». Incluye lo de la 1.5.0, que tampoco tuvo publicación.
Adjuntar los tres manuales: `docs/en/10-User-manual.pdf`, `docs/es/10-Manual-del-conversor.pdf` y `docs/10-Manual-do-conversor.pdf`.

~~~markdown
## What’s new

Important fix when anonymizing. In Word and ODT tables, and in tables with the labels in the first column and one person per column, some names could be left visible or be given another person’s code; now each person’s first name, surnames and ID number are kept together, whether they are in rows or in columns. If you anonymized documents with tables like these, convert them again and check them. Pages scanned sideways or upside down could come out as meaningless text; they are now turned before being read. Also, more stable reading of images, scans and screenshots: if the image reader (Tesseract) fails, the program tries a second time; if it fails again, it does not save the .md for that document and shows a code. In a folder or a .zip, it stops after 3 documents in a row with that failure and keeps what was already done. “Copy report” copies a technical summary with no file names or data: the program does not send it. Always check the result: no automatic detection finds everything.

**From version 1.5.0:** Reductor de tokens is now available in English: the interface, the user manual and the installer. If you already use the app in Spanish or Galician, it stays in your language. On a new installation it follows the Windows language: Spanish or Galician if Windows uses one of them, English otherwise; you can change it at any time at the top of the window. Converting to Markdown and the token savings work with documents in any language, but anonymization only detects personal data in documents in Spanish and Galician. Text recognition (OCR) now also reads English, and English page counters such as “Page 3 of 10” are removed. Always check the result: no automatic detection finds everything.

## Novedades

Corrección importante al anonimizar. En las tablas de Word y ODT, y en las tablas con los rótulos en la primera columna y una persona en cada columna, algún nombre podía quedar a la vista o llevar el código de otra persona; ahora se une el nombre, los apellidos y el DNI de cada persona, estén en filas o en columnas. Si anonimizaste documentos con tablas así, vuelve a convertirlos y revísalos. Las páginas escaneadas de lado o del revés podían salir con texto sin sentido; ahora se enderezan antes de leerlas. Además, más estabilidad al leer imágenes, escaneos y capturas: si el lector de imágenes (Tesseract) falla, el programa lo intenta una segunda vez; si vuelve a fallar, no guarda el .md de ese documento y lo avisa con un código. En una carpeta o un .zip, se para tras 3 documentos seguidos con ese fallo y conserva lo que ya estaba hecho. «Copiar informe» copia un resumen técnico sin nombres de archivo ni datos: el programa no lo envía. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

**De la versión 1.5.0:** Ahora también en inglés: la pantalla, el manual de uso y el instalador. Si usas la app en castellano o gallego, no cambia nada: sigue en tu idioma. Si la instalas de nuevo con Windows en otro idioma, se abre en inglés, y puedes cambiar el idioma cuando quieras en la parte de arriba de la ventana. Anonimizar sigue siendo solo para documentos en castellano y gallego. El reconocimiento de texto (OCR) lee ahora también el inglés. Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

## Novidades

Corrección importante ao anonimizar. Nas táboas de Word e ODT, e nas táboas cos rótulos na primeira columna e unha persoa en cada columna, algún nome podía quedar á vista ou levar o código doutra persoa; agora únense o nome, os apelidos e o DNI de cada persoa, estean en filas ou en columnas. Se anonimizaches documentos con táboas así, volve convertelos e revísaos. As páxinas escaneadas de lado ou do revés podían saír con texto sen sentido; agora endereítanse antes de lelas. Ademais, máis estabilidade ao ler imaxes, escaneos e capturas: se o lector de imaxes (Tesseract) falla, o programa téntao unha segunda vez; se volve fallar, non garda o .md dese documento e avísao cun código. Nun cartafol ou nun .zip, para tras 3 documentos seguidos con ese fallo e conserva o que xa estaba feito. «Copiar informe» copia un resumo técnico sen nomes de ficheiro nin datos: o programa non o envía. Revisa sempre o resultado: ningunha detección automática o atopa todo.

**Da versión 1.5.0:** Agora tamén en inglés: a pantalla, o manual de uso e o instalador. Se usas a app en galego ou castelán, non cambia nada: segue no teu idioma. Se a instalas de novo con Windows noutro idioma, ábrese en inglés, e podes cambiar o idioma cando queiras na parte de arriba da xanela. Anonimizar segue sendo só para documentos en galego e castelán. O recoñecemento de texto (OCR) le agora tamén o inglés. Revisa sempre o resultado: ningunha detección automática o atopa todo.

Paquete MSIX 1.5.1.0, publicado en la Microsoft Store el DD/MM/2026: https://apps.microsoft.com/detail/9NMM4DRL6FCC. Con Smart App Control activado, usa la versión de la Store.

Doble licencia EUPL-1.2 o AGPL-3.0. Se distribuye sin garantía.
~~~
