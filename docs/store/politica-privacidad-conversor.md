# Política de privacidad — Reductor de tokens (aplicación de escritorio)

*[Versión en galego más abajo.](#política-de-privacidade--reductor-de-tokens-aplicación-de-escritorio)*

*[English version below.](#privacy-policy--reductor-de-tokens-desktop-application)*

*Este texto se aplica desde la versión 1.4.0. El de las versiones anteriores sigue en https://github.com/jllfontan-bot/anonimizador-juridico/blob/main/docs/store/politica-privacidad-conversor.md.*

**Última actualización:** 13 de diciembre de 2026
**Desarrollador:** José Luis López Fontán (desarrollador particular). Aplicación gratuita y de código abierto (EUPL-1.2 o AGPL-3.0), sin ánimo de lucro.
**Contacto:** jllfontan@gmail.com

## Resumen

La aplicación **no recoge, no envía y no vende datos personales**. No tiene cuentas de usuario, ni publicidad, ni analítica, ni telemetría, no se conecta a internet y no abre ningún puerto en el ordenador. La aplicación no envía al desarrollador ningún dato de quien la usa ni de los documentos que convierte (ver «Datos que puede recibir el desarrollador»).

## Qué hace la aplicación

Convierte a Markdown (`.md`) los documentos que el usuario elige, con o sin anonimizarlos. Todo el proceso se hace **en el propio ordenador del usuario**:

- La lectura de los documentos, el reconocimiento de texto (OCR) y, en el modo anonimizado, la detección de datos personales funcionan sin conexión: todo lo necesario va dentro del paquete instalado.
- La interfaz es una ventana propia del programa (componente Microsoft Edge WebView2 de Windows) que llama directamente al programa, **sin servidor**: no hay ningún puerto abierto al que pueda conectarse otro programa o equipo.
- La aplicación no envía a internet ni los documentos, ni su contenido, ni los `.md` resultantes, ni ningún otro dato.
- Lo único que se abre fuera del programa, y solo si el usuario lo pulsa, es: el enlace al código fuente de «Acerca de» y, con la pantalla en inglés, el del texto oficial de la EUPL en inglés (web de la Comisión Europea), en su navegador; el manual de uso (un PDF del propio paquete), en el visor de PDF del sistema; y la carpeta de los resultados («Abrir carpeta»), en el Explorador de Windows.

## Datos que puede recibir el desarrollador

La aplicación no envía nada al desarrollador. Solo puede recibir:

- **Lo que el usuario le escriba** al correo de contacto: la dirección y el contenido del mensaje. Se usan solo para responder y se borran cuando ya no hacen falta para ello. Quien escribe puede pedir en ese mismo correo el acceso, la rectificación o la supresión de sus datos, oponerse a su tratamiento o pedir que se limite, y puede reclamar ante la Agencia Española de Protección de Datos (www.aepd.es). Por favor, no envíe documentos ni datos de otras personas.
- **Lo que Microsoft facilita a quien publica en la Microsoft Store:** estadísticas de conjunto (descargas, países, valoraciones y reseñas públicas) e informes de errores que recoge Windows según la configuración de diagnóstico de cada equipo. Los recoge y trata Microsoft según su declaración de privacidad; la aplicación no añade nada a esos informes.

## Los .md sin anonimizar

En el modo **sin anonimizar**, el `.md` conserva los datos personales del documento original, y el programa lo avisa. Si el usuario pasa ese `.md` a un servicio de inteligencia artificial en línea, los datos salen del equipo hacia ese servicio: lo decide y lo hace el usuario, fuera de esta aplicación, y se rige por las condiciones de ese servicio.

## Qué se guarda en el ordenador

La aplicación lee únicamente los archivos, carpetas y `.zip` que el usuario le indica y guarda:

- **Los `.md`**, junto al original o en la carpeta de salida que elija el usuario. El documento original nunca se modifica ni se borra.
- En la carpeta **`Documentos\Anonimizador`** del usuario:
  - `preferencias.json`: el idioma de la pantalla, si el usuario lo elige (si no, la aplicación usa el del sistema, que consulta en el propio ordenador, y guarda solo una marca que lo indica; en un equipo donde ya se usaba el programa guarda el castellano, el idioma de las versiones anteriores), y si el modo anonimizado revisa cada documento o es automático.
  - `reductor-peches.log`: cuándo se abrió y se cerró el programa y, si se cierra de golpe, el punto del código en el que estaba, sin datos ni nombres de los documentos. No se envía a nadie.
  - Solo si se usa el modo anonimizado, `datos_rexistro`: el **registro de correspondencias** entre cada código y la persona real y su **auditoría**, **cifrados**. Otra aplicación del mismo desarrollador instalada en el equipo puede usar esa misma carpeta y la misma clave, de modo que una persona reciba en ella el mismo código.
- La **clave de cifrado** del registro, en el **Administrador de credenciales de Windows**, separada de lo que cifra. Si no estuviera disponible (o en un registro antiguo que ya la guardaba así), la clave queda en un archivo `clave.key` dentro de la carpeta del registro: quien tenga entonces esa carpeta tiene también la clave.

Para leer un `.zip`, y para preparar los `.csv` de las hojas grandes, el programa usa una carpeta temporal del sistema que borra al terminar. Si en una carpeta elegida hay un `.zip`, se abre también (solo ese nivel: un `.zip` dentro de otro no se abre, y una conversión descomprime como mucho 2 GiB), y sus `.md` se guardan en una carpeta `<nombre del zip>-md` a su lado.

Si la carpeta Documentos del usuario se sincroniza con OneDrive u otro servicio en la nube, ese servicio copiará también estos archivos: lo hace el sistema, no la aplicación, y el registro viaja cifrado (la clave no está en esa carpeta, salvo en el caso del archivo `clave.key`).

Estos datos **no se borran al desinstalar** la aplicación, a propósito: sin el registro ya no se podría saber a quién corresponde cada código. Para eliminarlos, el usuario puede borrar la carpeta `Documentos\Anonimizador` y, en el Administrador de credenciales de Windows (Credenciales de Windows), las entradas que llevan «anonimizador-xuridico» en el nombre. Esa carpeta y esas entradas son las mismas que usa la otra aplicación del mismo desarrollador, si está instalada: al borrarlas se eliminan también sus datos (su registro y sus preferencias), y ya no se podrá saber a quién corresponde cada código de los documentos anonimizados con cualquiera de las dos.

## Responsabilidad sobre los datos de los documentos

Los documentos que se convierten pueden contener datos personales de terceros. **El usuario (o la organización para la que trabaja) es el responsable del tratamiento** de esos datos conforme al Reglamento (UE) 2016/679 (RGPD) y a la Ley Orgánica 3/2018 (LOPDGDD): decide qué documentos convierte, en qué modo, a quién pasa los `.md` y cuánto tiempo los conserva. El desarrollador no accede a esos datos ni los trata por cuenta de nadie.

En el modo anonimizado, mientras se conserve el registro, los `.md` están **seudonimizados** (art. 4.5 RGPD), no anonimizados de forma irreversible. Además, ningún sistema automático detecta todos los datos personales de un documento real: la revisión final corresponde al usuario.

## Menores

La aplicación es una herramienta profesional y no está dirigida a menores. No recoge datos de nadie.

## Cambios

Cualquier cambio de esta política se publicará en esta misma dirección, con su fecha. Si una versión futura añadiera alguna función que se conecte a internet, esta política se actualizará antes de publicarla, indicando qué se envía, a quién y cuándo.

---

# Política de privacidade — Reductor de tokens (aplicación de escritorio)

*Este texto aplícase desde a versión 1.4.0. O das versións anteriores segue en https://github.com/jllfontan-bot/anonimizador-juridico/blob/main/docs/store/politica-privacidad-conversor.md.*

**Última actualización:** 13 de decembro de 2026
**Desenvolvedor:** José Luis López Fontán (desenvolvedor particular). Aplicación gratuíta e de código aberto (EUPL-1.2 ou AGPL-3.0), sen ánimo de lucro.
**Contacto:** jllfontan@gmail.com

## Resumo

A aplicación **non recolle, non envía e non vende datos persoais**. Non ten contas de usuario, nin publicidade, nin analítica, nin telemetría, non se conecta a internet e non abre ningún porto no ordenador. A aplicación non lle envía ao desenvolvedor ningún dato de quen a usa nin dos documentos que converte (ver «Datos que pode recibir o desenvolvedor»).

## Que fai a aplicación

Converte a Markdown (`.md`) os documentos que o usuario escolle, con ou sen anonimizalos. Todo o proceso faise **no propio ordenador do usuario**:

- A lectura dos documentos, o recoñecemento de texto (OCR) e, no modo anonimizado, a detección de datos persoais funcionan sen conexión: todo o necesario vai dentro do paquete instalado.
- A interface é unha xanela propia do programa (compoñente Microsoft Edge WebView2 de Windows) que chama directamente ao programa, **sen servidor**: non hai ningún porto aberto ao que se poida conectar outro programa ou equipo.
- A aplicación non envía a internet nin os documentos, nin o seu contido, nin os `.md` resultantes, nin ningún outro dato.
- O único que se abre fóra do programa, e só se o usuario o preme, é: a ligazón ao código fonte de «Acerca de» e, coa pantalla en inglés, a do texto oficial da EUPL en inglés (web da Comisión Europea), no seu navegador; o manual de uso (un PDF do propio paquete), no visor de PDF do sistema; e o cartafol dos resultados («Abrir cartafol»), no Explorador de Windows.

## Datos que pode recibir o desenvolvedor

A aplicación non lle envía nada ao desenvolvedor. Só pode recibir:

- **O que o usuario lle escriba** ao correo de contacto: o enderezo e o contido da mensaxe. Úsanse só para responder e bórranse cando xa non fan falta para iso. Quen escribe pode pedir nese mesmo correo o acceso, a rectificación ou a supresión dos seus datos, oporse ao seu tratamento ou pedir que se limite, e pode reclamar ante a Axencia Española de Protección de Datos (www.aepd.es). Por favor, non envíe documentos nin datos doutras persoas.
- **O que Microsoft facilita a quen publica na Microsoft Store:** estatísticas de conxunto (descargas, países, valoracións e recensións públicas) e informes de erros que recolle Windows segundo a configuración de diagnóstico de cada equipo. Recólleos e trátaos Microsoft segundo a súa declaración de privacidade; a aplicación non engade nada a eses informes.

## Os .md sen anonimizar

No modo **sen anonimizar**, o `.md` conserva os datos persoais do documento orixinal, e o programa avísao. Se o usuario pasa ese `.md` a un servizo de intelixencia artificial en liña, os datos saen do equipo cara a ese servizo: decídeo e faino o usuario, fóra desta aplicación, e réxese polas condicións dese servizo.

## Que se garda no ordenador

A aplicación le unicamente os ficheiros, cartafoles e `.zip` que o usuario lle indica e garda:

- **Os `.md`**, canda o orixinal ou no cartafol de saída que escolla o usuario. O documento orixinal nunca se modifica nin se borra.
- No cartafol **`Documentos\Anonimizador`** do usuario:
  - `preferencias.json`: o idioma da pantalla, se o usuario o escolle (se non, a aplicación usa o do sistema, que consulta no propio ordenador, e garda só unha marca que o indica; nun equipo onde xa se usaba o programa garda o castelán, o idioma das versións anteriores), e se o modo anonimizado revisa cada documento ou é automático.
  - `reductor-peches.log`: cando se abriu e se pechou o programa e, se se pecha de golpe, o punto do código no que estaba, sen datos nin nomes dos documentos. Non se envía a ninguén.
  - Só se se usa o modo anonimizado, `datos_rexistro`: o **rexistro de correspondencias** entre cada código e a persoa real e a súa **auditoría**, **cifrados**. Outra aplicación do mesmo desenvolvedor instalada no equipo pode usar ese mesmo cartafol e a mesma clave, de modo que unha persoa reciba nela o mesmo código.
- A **clave de cifrado** do rexistro, no **Administrador de credenciais de Windows**, separada do que cifra. Se non estivese dispoñible (ou nun rexistro antigo que xa a gardaba así), a clave queda nun ficheiro `clave.key` dentro do cartafol do rexistro: quen teña entón ese cartafol ten tamén a clave.

Para ler un `.zip`, e para preparar os `.csv` das follas grandes, o programa usa un cartafol temporal do sistema que borra ao rematar. Se nun cartafol escollido hai un `.zip`, ábrese tamén (só ese nivel: un `.zip` dentro doutro non se abre, e unha conversión descomprime como moito 2 GiB), e os seus `.md` gárdanse nun cartafol `<nome do zip>-md` ao seu carón.

Se o cartafol Documentos do usuario se sincroniza con OneDrive ou outro servizo na nube, ese servizo copiará tamén estes ficheiros: faino o sistema, non a aplicación, e o rexistro viaxa cifrado (a clave non está nese cartafol, agás no caso do ficheiro `clave.key`).

Estes datos **non se borran ao desinstalar** a aplicación, a propósito: sen o rexistro xa non se podería saber a quen corresponde cada código. Para eliminalos, o usuario pode borrar o cartafol `Documentos\Anonimizador` e, no Administrador de credenciais de Windows (Credenciais de Windows), as entradas que levan «anonimizador-xuridico» no nome. Ese cartafol e esas entradas son os mesmos que usa a outra aplicación do mesmo desenvolvedor, se está instalada: ao borralos elimínanse tamén os seus datos (o seu rexistro e as súas preferencias), e xa non se poderá saber a quen corresponde cada código dos documentos anonimizados con calquera das dúas.

## Responsabilidade sobre os datos dos documentos

Os documentos que se converten poden conter datos persoais de terceiros. **O usuario (ou a organización para a que traballa) é o responsable do tratamento** deses datos conforme ao Regulamento (UE) 2016/679 (RXPD) e á Lei orgánica 3/2018 (LOPDGDD): decide que documentos converte, en que modo, a quen pasa os `.md` e canto tempo os conserva. O desenvolvedor non accede a eses datos nin os trata por conta de ninguén.

No modo anonimizado, mentres se conserve o rexistro, os `.md` están **seudonimizados** (art. 4.5 RXPD), non anonimizados de forma irreversible. Ademais, ningún sistema automático detecta todos os datos persoais dun documento real: a revisión final correspóndelle ao usuario.

## Menores

A aplicación é unha ferramenta profesional e non está dirixida a menores. Non recolle datos de ninguén.

## Cambios

Calquera cambio desta política publicarase neste mesmo enderezo, coa súa data. Se unha versión futura engadise algunha función que se conecte a internet, esta política actualizarase antes de publicala, indicando que se envía, a quen e cando.

---

# Privacy policy — Reductor de tokens (desktop application)

*This English version is a courtesy translation. The Spanish version above is the one that applies: if this translation differs from it in any way, the Spanish version prevails.*

*This text applies from version 1.4.0 onwards. The text for earlier versions remains at https://github.com/jllfontan-bot/anonimizador-juridico/blob/main/docs/store/politica-privacidad-conversor.md.*

**Last updated:** 13 December 2026
**Developer:** José Luis López Fontán (individual developer). Free, open-source application (EUPL-1.2 or AGPL-3.0), not for profit.
**Contact:** jllfontan@gmail.com

## Summary

The application **does not collect, send or sell personal data**. It has no user accounts, no advertising, no analytics and no telemetry, it does not connect to the internet and it does not open any port on the computer. The application does not send the developer any data about the person using it or about the documents it converts (see “Data the developer may receive”).

## What the application does

It converts the documents chosen by the user to Markdown (`.md`), with or without anonymizing them. The whole process takes place **on the user’s own computer**:

- Reading the documents, text recognition (OCR) and, in anonymized mode, the detection of personal data work offline: everything needed is included in the installed package.
- The interface is the program’s own window (the Microsoft Edge WebView2 component of Windows), which calls the program directly, **without a server**: there is no open port that another program or computer could connect to.
- The application does not send to the internet the documents, their content, the resulting `.md` files or any other data.
- The only things opened outside the program, and only if the user clicks on them, are: the link to the source code in “About” and, with the interface in English, the link to the official English text of the EUPL (European Commission website), in the user’s browser; the user manual (a PDF included in the package), in the system’s PDF viewer; and the results folder (“Open folder”), in Windows File Explorer.

## Data the developer may receive

The application sends nothing to the developer. The developer can only receive:

- **What the user writes** to the contact email address: the address and the content of the message. They are used only to reply and are deleted when they are no longer needed for that purpose. Whoever writes may request, in that same email, access to, rectification or erasure of their data, object to its processing or ask for it to be restricted, and may lodge a complaint with the Spanish Data Protection Agency (AEPD, www.aepd.es). Please do not send documents or data about other people.
- **What Microsoft makes available to publishers in the Microsoft Store:** aggregate statistics (downloads, countries, public ratings and reviews) and error reports collected by Windows according to the diagnostic settings of each computer. They are collected and processed by Microsoft under its privacy statement; the application adds nothing to those reports.

## .md files that are not anonymized

In the mode **without anonymizing**, the `.md` file keeps the personal data of the original document, and the program warns about this. If the user gives that `.md` file to an online artificial intelligence service, the data leaves the computer for that service: this is decided and done by the user, outside this application, and is governed by the terms of that service.

## What is stored on the computer

The application only reads the files, folders and `.zip` files that the user points it to, and stores:

- **The `.md` files**, next to the original or in the output folder chosen by the user. The original document is never modified or deleted.
- In the user’s **`Documents\Anonimizador`** folder:
  - `preferencias.json`: the interface language, if the user chooses one (otherwise the application uses the system language, which it checks on the computer itself, and only stores a flag saying so; on a computer where the program was already in use, it stores Spanish, the language of earlier versions), and whether the anonymized mode reviews each document or is automatic.
  - `reductor-peches.log`: when the program was opened and closed and, if it closes unexpectedly, the point in the code where it was, with no data or names from the documents. It is not sent to anyone.
  - Only if the anonymized mode is used, `datos_rexistro`: the **mapping register** between each code and the real person, and its **audit log**, both **encrypted**. Another application from the same developer installed on the computer may use that same folder and the same key, so that a person receives the same code in that other application.
- The register’s **encryption key**, in the **Windows Credential Manager**, separate from what it encrypts. If that is not available (or in an old register that already stored it this way), the key is kept in a `clave.key` file inside the register folder: anyone who then has that folder also has the key.

To read a `.zip` file, and to prepare the `.csv` files for large sheets, the program uses a temporary system folder that it deletes when it finishes. If a chosen folder contains a `.zip` file, it is opened too (only that level: a `.zip` inside another one is not opened, and one conversion decompresses at most 2 GiB), and its `.md` files are saved in a `<zip name>-md` folder next to it.

If the user’s Documents folder is synchronized with OneDrive or another cloud service, that service will also copy these files: this is done by the system, not by the application, and the register travels encrypted (the key is not in that folder, except in the case of the `clave.key` file).

This data is **not deleted when the application is uninstalled**, on purpose: without the register it would no longer be possible to know who each code refers to. To remove it, the user can delete the `Documents\Anonimizador` folder and, in the Windows Credential Manager (Windows Credentials), the entries that have “anonimizador-xuridico” in their name. That folder and those entries are the same ones used by the other application from the same developer, if it is installed: deleting them also removes its data (its register and its preferences), and it will no longer be possible to know who each code refers to in the documents anonymized with either of the two.

## Responsibility for the data in the documents

The documents that are converted may contain personal data of third parties. **The user (or the organization they work for) is the controller** of that data under Regulation (EU) 2016/679 (GDPR) and Spanish Organic Law 3/2018 (LOPDGDD): they decide which documents to convert, in which mode, to whom they give the `.md` files and how long they keep them. The developer does not access that data or process it on anyone’s behalf.

In anonymized mode, as long as the register is kept, the `.md` files are **pseudonymized** (Article 4(5) GDPR), not irreversibly anonymized. In addition, no automatic system detects all the personal data in a real document: the final review is the user’s responsibility.

## Minors

The application is a professional tool and is not aimed at minors. It does not collect anyone’s data.

## Changes

Any change to this policy will be published at this same address, with its date. If a future version were to add any feature that connects to the internet, this policy will be updated before that version is published, stating what is sent, to whom and when.
