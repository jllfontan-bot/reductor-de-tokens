# Ficha de la Microsoft Store — Reductor de tokens

> **BORRADOR (28/11/2026) para la versión 1.4.0, sin publicar.** Pendiente de valoración jurídica y de
> aprobación. No pegar en Partner Center hasta entonces.

Textos para Partner Center (Store ID `9NMM4DRL6FCC`). Es una **aplicación propia**, con su ficha,
su certificación y su clasificación IARC; no se presenta junto a ninguna otra. Idiomas del paquete: español (España, `es-ES`) y gallego (`gl-ES`), los
dos declarados en `instalador/msix/AppxManifest-conversor.xml`, así que Partner Center pedirá una
ficha para cada uno.

## Antes de enviar
0. La identidad del paquete NO cambia (por dentro sigue siendo «Conversor de archivos para IA»,
   `JosLuisLpezFontn.ConversordearchivosparaIA`); el nombre visible es «Reductor de tokens».
1. Identidad del paquete (*Product identity* de Partner Center), ya en el manifiesto:
   `JosLuisLpezFontn.ConversordearchivosparaIA`, `CN=D4ECC9E2-BE4E-46B0-A68D-EF12B55919C3`,
   «José Luis López Fontán»; PFN `JosLuisLpezFontn.ConversordearchivosparaIA_90j83w49ny88e`.
2. Las tres URL de abajo (repositorio propio) **todavía no existen**: crear el repositorio público con el código
   fuente y comprobar que abren **antes** de distribuir el paquete o enviar la ficha (EUPL).
3. La frase de las condiciones y de la política sobre revertir los códigos con otra aplicación del mismo
   desarrollador solo es cierta cuando está publicada la versión de esa aplicación que admite este registro:
   publicarla antes o a la vez.
4. Compilar el paquete con el workflow «Paquete MSIX (Microsoft Store)» (etiqueta `msix-v1.4.0`) y probar en
   Windows la copia firmada de prueba, actualizando desde la 1.3.0 con un registro ya usado.
5. Subir `Reductor-de-tokens-1.4.0.0-x64.msix` (artefacto `paquete-msix-store`).

## Pricing and availability
- Precio: **Gratis**. Sin compras dentro de la aplicación.
- Mercados: todos (por defecto).
- Visibilidad: pública.

## Properties
- Categoría: **Productividad**. Alternativa: Empresa › Legal y RR. HH. (el programa sirve para
  cualquier documento, pero el modo anonimizado está pensado para despachos).
- URL de la política de privacidad:
  `https://github.com/jllfontan-bot/reductor-de-tokens/blob/main/docs/store/politica-privacidad-conversor.md`
- Condiciones de uso propias del Reductor (es y gl en el mismo archivo; las de la 1.4.0, pendientes de aprobación):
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
  internet ni abre ningún puerto; solo el enlace al código fuente de «Acerca de» se abre en el
  navegador del sistema, y únicamente si el usuario lo pulsa.
- Resultado esperado: apta para todos los públicos (PEGI 3 / equivalente).

## Store listing (es-ES)

**Nombre:** Reductor de tokens

**Descripción corta** (≤ 270 caracteres):
Convierte documentos a Markdown (.md) en tu propio ordenador, con o sin anonimizar, para pasárselos
a una IA gastando menos tokens: PDF (también escaneados), Word, LibreOffice, hojas de cálculo,
presentaciones, páginas web y correos. Sin internet.

**Descripción:**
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
• Convertir anonimizando: los nombres, DNI y demás datos personales pasan a códigos, y la correspondencia queda en un registro cifrado propio del programa, en tu ordenador (Documentos\Reductor de tokens), de modo que una persona recibe siempre el mismo código. Por defecto revisas cada documento antes de guardarlo. En modo automático no se detiene: cada .md lo indica (revisado: no), los que tienen posibles fugas llevan además «posibles_fugas» en la cabecera y, al terminar, el resumen lista los documentos con posibles fugas, con un botón «Revisar» para cada uno. Revisa siempre todos los .md antes de usarlos: ninguna detección automática lo encuentra todo.
• Las hojas de cálculo (.xlsx, .ods, .csv) también se convierten anonimizando, celda a celda; sus hojas, filas y columnas ocultas van entonces al .md, anonimizadas, y el programa avisa de lo principal que no pasa al .md (gráficos, imágenes, enlaces…). Las presentaciones, páginas web y correos solo se convierten sin anonimizar, hasta que cada formato tenga sus propias pruebas de fugas.

TODO EN LOCAL, SIN PUERTOS ABIERTOS
No hay cuentas, ni publicidad, ni analítica. El programa no se conecta a internet ni abre ningún puerto en el ordenador: la ventana llama directamente al programa, sin servidor. El reconocimiento de texto y todo lo necesario van dentro del paquete.

Interfaz en castellano o gallego. Software libre con doble licencia, a tu elección: EUPL v1.2 o AGPL-3.0, con el código fuente publicado. Se distribuye sin garantía: revisa siempre el resultado antes de usarlo.

Desarrollado con la ayuda de Claude, la inteligencia artificial de Anthropic. El programa no está afiliado a Anthropic. Claude y Anthropic son marcas de Anthropic, PBC.

**Novedades de esta versión (1.4.0):**
El Reductor de tokens tiene ahora su propio registro de correspondencias, en Documentos\Reductor de tokens. Si ya habías anonimizado con una versión anterior, la primera vez que anonimices se copia el registro que usabas (en Documentos\Anonimizador), sin moverlo ni borrarlo, y el programa te avisa: los códigos que tenías siguen valiendo y las personas nuevas reciben códigos desde PERSONA_500001. Desde entonces los dos registros van por separado. Se conservan el idioma y la elección entre revisar y automático.

**Novedades de la versión 1.3.0:**
Las hojas de cálculo (.xlsx, .ods, .csv) ahora también se convierten anonimizando, celda a celda. Sus hojas, filas y columnas ocultas van entonces al .md, anonimizadas, y el programa avisa de lo principal que no pasa al .md (gráficos, imágenes, enlaces…). Al anonimizar, una hoja grande va entera al .md, sin .csv aparte. En el modo anonimizado también se tapa el nombre de usuario en las rutas de archivo (C:\Users\…). Las notas al pie y finales, los cuadros de texto y los controles de contenido de los .docx, que antes no pasaban al .md, ahora sí pasan (al anonimizar, anonimizados). Revisa siempre el resultado: ninguna detección automática lo encuentra todo.

**Novedades de la versión 1.2.0:**
Un .zip dentro de una carpeta también se convierte (solo ese nivel, hasta 2 GiB descomprimidos por conversión), y sus .md quedan en una carpeta «<nombre>-md» a su lado. En modo anonimizado automático la conversión ya no se detiene: al final verás los documentos con posibles fugas y podrás revisarlos uno a uno con el botón «Revisar». Correcciones en la detección de datos personales (por ejemplo, en las tablas de titulares del Catastro).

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
- Registro cifrado propio en tu ordenador: cada persona, siempre el mismo código
- Revisión de cada documento por defecto, o automático
- Avisos claros en el modo sin anonimizar
- Sin servidor ni puertos abiertos
- Interfaz en castellano y gallego
- Software libre (EUPL-1.2 o AGPL-3.0). Sin cuentas, publicidad ni recogida de datos
- Desarrollado con la ayuda de Claude, la IA de Anthropic (sin afiliación a Anthropic)

**Palabras clave** (hasta 7): markdown, convertir PDF, IA, tokens, anonimizar, documentos jurídicos, inteligencia artificial
(sin «Claude»: una marca ajena como palabra clave puede chocar con las normas de la Store)

**Capturas:** 6 por idioma, de 1920×1080, con datos inventados, con pie de foto: «Acerca de», inicio,
progreso, resultado anonimizado, resultado y revisión. Se generan con
`CAPTURAS_STORE=<cartafol> .venv/bin/python docs/fonte/capturar_pantallas_conversor.py es|gl`.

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
• Converter anonimizando: os nomes, DNI e demais datos persoais pasan a códigos, e a correspondencia queda nun rexistro cifrado propio do programa, no teu ordenador (Documentos\Reductor de tokens), de modo que unha persoa recibe sempre o mesmo código. Por defecto revisas cada documento antes de gardalo. En modo automático non se detén: cada .md indícao (revisado: non), os que teñen posibles fugas levan ademais «posibles_fugas» na cabeceira e, ao rematar, o resumo lista os documentos con posibles fugas, cun botón «Revisar» para cada un. Revisa sempre todos os .md antes de usalos: ningunha detección automática o atopa todo.
• As follas de cálculo (.xlsx, .ods, .csv) tamén se converten anonimizando, cela a cela; as súas follas, filas e columnas agochadas van entón ao .md, anonimizadas, e o programa avisa do principal que non pasa ao .md (gráficos, imaxes, ligazóns…). As presentacións, páxinas web e correos só se converten sen anonimizar, ata que cada formato teña as súas propias probas de fugas.

TODO EN LOCAL, SEN PORTOS ABERTOS
Non hai contas, nin publicidade, nin analítica. O programa non se conecta a internet nin abre ningún porto no ordenador: a xanela chama directamente ao programa, sen servidor. O recoñecemento de texto e todo o necesario van dentro do paquete.

Interface en castelán ou galego. Software libre con dobre licenza, á túa escolla: EUPL v1.2 ou AGPL-3.0, co código fonte publicado. Distribúese sen garantía: revisa sempre o resultado antes de usalo.

Desenvolvido coa axuda de Claude, a intelixencia artificial de Anthropic. O programa non está afiliado a Anthropic. Claude e Anthropic son marcas de Anthropic, PBC.

**Novidades desta versión (1.4.0):**
O Reductor de tokens ten agora o seu propio rexistro de correspondencias, en Documentos\Reductor de tokens. Se xa anonimizaras cunha versión anterior, a primeira vez que anonimices cópiase o rexistro que usabas (en Documentos\Anonimizador), sen movelo nin borralo, e o programa avísate: os códigos que tiñas seguen valendo e as persoas novas reciben códigos desde PERSOA_500001. Desde entón os dous rexistros van por separado. Consérvanse o idioma e a escolla entre revisar e automático.

**Novidades da versión 1.3.0:**
As follas de cálculo (.xlsx, .ods, .csv) agora tamén se converten anonimizando, cela a cela. As súas follas, filas e columnas agochadas van entón ao .md, anonimizadas, e o programa avisa do principal que non pasa ao .md (gráficos, imaxes, ligazóns…). Ao anonimizar, unha folla grande vai enteira ao .md, sen .csv á parte. No modo anonimizado tamén se tapa o nome de usuario nas rutas de ficheiro (C:\Users\…). As notas ao pé e finais, os cadros de texto e os controis de contido dos .docx, que antes non pasaban ao .md, agora si pasan (ao anonimizar, anonimizados). Revisa sempre o resultado: ningunha detección automática o atopa todo.

**Novidades da versión 1.2.0:**
Un .zip dentro dun cartafol tamén se converte (só ese nivel, ata 2 GiB descomprimidos por conversión), e os seus .md quedan nun cartafol «<nome>-md» ao seu carón. En modo anonimizado automático a conversión xa non se detén: ao final verás os documentos con posibles fugas e poderás revisalos un a un co botón «Revisar». Correccións na detección de datos persoais (por exemplo, nas táboas de titulares do Catastro).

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
- Rexistro cifrado propio no teu ordenador: cada persoa, sempre o mesmo código
- Revisión de cada documento por defecto, ou automático
- Avisos claros no modo sen anonimizar
- Sen servidor nin portos abertos
- Interface en castelán e galego
- Software libre (EUPL-1.2 ou AGPL-3.0). Sen contas, publicidade nin recollida de datos
- Desenvolvido coa axuda de Claude, a IA de Anthropic (sen afiliación a Anthropic)

**Palabras clave** (ata 7): markdown, converter PDF, IA, tokens, anonimizar, documentos xurídicos, intelixencia artificial

**Información de copyright** e **termos de licenza adicionais:** os mesmos ca na ficha en castelán.
