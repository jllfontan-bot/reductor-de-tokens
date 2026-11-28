# Política de privacidad — Reductor de tokens (aplicación de escritorio)

*[Versión en galego más abajo.](#política-de-privacidade--reductor-de-tokens-aplicación-de-escritorio)*

> **BORRADOR (28/11/2026) para la versión 1.4.0, sin publicar.** Pendiente de valoración jurídica y de
> aprobación: no es un texto vigente y no sustituye al publicado para las versiones anteriores.

**Última actualización:** borrador del 28 de noviembre de 2026
**Desarrollador:** José Luis López Fontán (desarrollador particular). Aplicación gratuita y de código abierto (EUPL-1.2 o AGPL-3.0), sin ánimo de lucro.
**Contacto:** jllfontan@gmail.com

## Resumen

La aplicación **no recoge, no envía y no vende datos personales**. No tiene cuentas de usuario, ni publicidad, ni analítica, ni telemetría, no se conecta a internet y no abre ningún puerto en el ordenador. La aplicación no envía al desarrollador ningún dato de quien la usa ni de los documentos que convierte (ver «Datos que puede recibir el desarrollador»).

## Qué hace la aplicación

Convierte a Markdown (`.md`) los documentos que el usuario elige, con o sin anonimizarlos. Todo el proceso se hace **en el propio ordenador del usuario**:

- La lectura de los documentos, el reconocimiento de texto (OCR) y, en el modo anonimizado, la detección de datos personales funcionan sin conexión: todo lo necesario va dentro del paquete instalado.
- La interfaz es una ventana propia del programa (componente Microsoft Edge WebView2 de Windows) que llama directamente al programa, **sin servidor**: no hay ningún puerto abierto al que pueda conectarse otro programa o equipo.
- La aplicación no envía a internet ni los documentos, ni su contenido, ni los `.md` resultantes, ni ningún otro dato.
- Lo único que se abre fuera del programa, y solo si el usuario lo pulsa, es: el enlace al código fuente de «Acerca de», en su navegador; el manual de uso (un PDF del propio paquete), en el visor de PDF del sistema; y la carpeta de los resultados («Abrir carpeta»), en el Explorador de Windows.

## Datos que puede recibir el desarrollador

La aplicación no envía nada al desarrollador. Solo puede recibir:

- **Lo que el usuario le escriba** al correo de contacto: la dirección y el contenido del mensaje. Se usan solo para responder y se borran cuando ya no hacen falta para ello. Quien escribe puede pedir en ese mismo correo el acceso, la rectificación o la supresión de sus datos, oponerse a su tratamiento o pedir que se limite, y puede reclamar ante la Agencia Española de Protección de Datos (www.aepd.es). Por favor, no envíe documentos ni datos de otras personas.
- **Lo que Microsoft facilita a quien publica en la Microsoft Store:** estadísticas de conjunto (descargas, países, valoraciones y reseñas públicas) e informes de errores que recoge Windows según la configuración de diagnóstico de cada equipo. Los recoge y trata Microsoft según su declaración de privacidad; la aplicación no añade nada a esos informes.

## Los .md sin anonimizar

En el modo **sin anonimizar**, el `.md` conserva los datos personales del documento original, y el programa lo avisa. Si el usuario pasa ese `.md` a un servicio de inteligencia artificial en línea, los datos salen del equipo hacia ese servicio: lo decide y lo hace el usuario, fuera de esta aplicación, y se rige por las condiciones de ese servicio.

## Qué se guarda en el ordenador

La aplicación lee únicamente los archivos, carpetas y `.zip` que el usuario le indica y guarda:

- **Los `.md`**, junto al original o en la carpeta de salida que elija el usuario. El documento original nunca se modifica ni se borra.
- En la carpeta **`Documentos\Reductor de tokens`** del usuario:
  - `preferencias.json`: el idioma elegido y si el modo anonimizado revisa cada documento o es automático.
  - Solo si se usa el modo anonimizado, `datos_rexistro`: el **registro de correspondencias** entre cada código y la persona real y su **auditoría**, **cifrados**. Es el registro propio de esta aplicación; las personas que se registran en él por primera vez reciben códigos desde `PERSONA_500001`.
- La **clave de cifrado** del registro, en el **Administrador de credenciales de Windows**, separada de lo que cifra, en una entrada con «reductor-de-tokens» en el nombre. Si el Administrador de credenciales no estuviera disponible (o si el registro anterior, del que se copia, ya guardaba la clave en un archivo), la clave queda en un archivo `clave.key` dentro de la carpeta del registro: quien tenga entonces esa carpeta tiene también la clave.

Si la carpeta Documentos del usuario se sincroniza con OneDrive u otro servicio en la nube, ese servicio copiará también estos archivos: lo hace el sistema, no la aplicación. El registro viaja cifrado y la clave no está en esa carpeta, salvo en el caso del archivo `clave.key`.

### Si se usó una versión anterior (hasta la 1.3.0)

Esas versiones guardaban las preferencias y el registro en la carpeta **`Documentos\Anonimizador`**, que otra aplicación del mismo desarrollador instalada en el equipo puede usar también. Desde la 1.4.0:

- Al abrirse, si todavía no tiene preferencias propias, copia de las anteriores **solo** el idioma y la elección entre revisar y automático.
- La primera vez que se anonimiza, si todavía no tiene registro propio y existe el anterior, lo **copia entero** (todas sus correspondencias y su auditoría, también las que hubiera creado la otra aplicación), comprueba que la copia se puede descifrar, guarda la misma clave en una entrada nueva («reductor-de-tokens»), anota la copia en la auditoría nueva y avisa al usuario. No copia las revisiones pendientes de la otra aplicación.
- **Copia, no mueve:** no borra ni cambia ningún dato del registro anterior ni su clave. Quedan por tanto **dos copias** de esos datos en el equipo.
- A partir de la copia cada registro sigue por separado: las personas que ya estaban conservan su código y una persona nueva puede recibir un código distinto en cada aplicación.
- Si la copia falla, no se crea un registro vacío ni se anonimiza nada; se puede seguir convirtiendo sin anonimizar.

### Revertir los códigos

El Reductor de tokens no revierte la anonimización: no muestra qué persona hay detrás de cada código. Pero otra aplicación del mismo desarrollador, en una versión que admita este registro, puede abrirlo y revertir sus códigos si tiene acceso a la carpeta y a su clave (en el caso normal, desde la misma cuenta de usuario de Windows).

### Cómo eliminar estos datos

Estos datos **no se borran al desinstalar** la aplicación, a propósito: sin el registro ya no se podría saber a quién corresponde cada código. Para eliminarlos, el usuario puede borrar la carpeta `Documentos\Reductor de tokens` y, en el Administrador de credenciales de Windows (Credenciales de Windows), las entradas que llevan «reductor-de-tokens» en el nombre. Quien usó una versión anterior conserva además `Documentos\Anonimizador` y las entradas que llevan «anonimizador-xuridico»: antes de borrarlos debe comprobar que ninguna otra aplicación los necesita. Si se borra solo el registro propio y el anterior sigue ahí, la siguiente vez que se anonimice se volverá a copiar.

Para leer un `.zip`, y para preparar los `.csv` de las hojas grandes, el programa usa una carpeta temporal del sistema que borra al terminar. Si en una carpeta elegida hay un `.zip`, se abre también (solo ese nivel: un `.zip` dentro de otro no se abre, y una conversión descomprime como mucho 2 GiB), y sus `.md` se guardan en una carpeta `<nombre del zip>-md` a su lado.

## Responsabilidad sobre los datos de los documentos

Los documentos que se convierten pueden contener datos personales de terceros. **El usuario (o la organización para la que trabaja) es el responsable del tratamiento** de esos datos conforme al Reglamento (UE) 2016/679 (RGPD) y a la Ley Orgánica 3/2018 (LOPDGDD): decide qué documentos convierte, en qué modo, a quién pasa los `.md` y cuánto tiempo los conserva. El desarrollador no accede a esos datos ni los trata por cuenta de nadie.

En el modo anonimizado, mientras se conserve el registro, los `.md` están **seudonimizados** (art. 4.5 RGPD), no anonimizados de forma irreversible. Además, ningún sistema automático detecta todos los datos personales de un documento real: la revisión final corresponde al usuario.

## Menores

La aplicación es una herramienta profesional y no está dirigida a menores. No recoge datos de nadie.

## Cambios

Cualquier cambio de esta política se publicará en esta misma dirección, con su fecha. Si una versión futura añadiera alguna función que se conecte a internet, esta política se actualizará antes de publicarla, indicando qué se envía, a quién y cuándo.

---

# Política de privacidade — Reductor de tokens (aplicación de escritorio)

> **BORRADOR (28/11/2026) para a versión 1.4.0, sen publicar.** Pendente de valoración xurídica e de
> aprobación: non é un texto vixente e non substitúe ao publicado para as versións anteriores.

**Última actualización:** borrador do 28 de novembro de 2026
**Desenvolvedor:** José Luis López Fontán (desenvolvedor particular). Aplicación gratuíta e de código aberto (EUPL-1.2 ou AGPL-3.0), sen ánimo de lucro.
**Contacto:** jllfontan@gmail.com

## Resumo

A aplicación **non recolle, non envía e non vende datos persoais**. Non ten contas de usuario, nin publicidade, nin analítica, nin telemetría, non se conecta a internet e non abre ningún porto no ordenador. A aplicación non lle envía ao desenvolvedor ningún dato de quen a usa nin dos documentos que converte (ver «Datos que pode recibir o desenvolvedor»).

## Que fai a aplicación

Converte a Markdown (`.md`) os documentos que o usuario escolle, con ou sen anonimizalos. Todo o proceso faise **no propio ordenador do usuario**:

- A lectura dos documentos, o recoñecemento de texto (OCR) e, no modo anonimizado, a detección de datos persoais funcionan sen conexión: todo o necesario vai dentro do paquete instalado.
- A interface é unha xanela propia do programa (compoñente Microsoft Edge WebView2 de Windows) que chama directamente ao programa, **sen servidor**: non hai ningún porto aberto ao que se poida conectar outro programa ou equipo.
- A aplicación non envía a internet nin os documentos, nin o seu contido, nin os `.md` resultantes, nin ningún outro dato.
- O único que se abre fóra do programa, e só se o usuario o preme, é: a ligazón ao código fonte de «Acerca de», no seu navegador; o manual de uso (un PDF do propio paquete), no visor de PDF do sistema; e o cartafol dos resultados («Abrir cartafol»), no Explorador de Windows.

## Datos que pode recibir o desenvolvedor

A aplicación non lle envía nada ao desenvolvedor. Só pode recibir:

- **O que o usuario lle escriba** ao correo de contacto: o enderezo e o contido da mensaxe. Úsanse só para responder e bórranse cando xa non fan falta para iso. Quen escribe pode pedir nese mesmo correo o acceso, a rectificación ou a supresión dos seus datos, oporse ao seu tratamento ou pedir que se limite, e pode reclamar ante a Axencia Española de Protección de Datos (www.aepd.es). Por favor, non envíe documentos nin datos doutras persoas.
- **O que Microsoft facilita a quen publica na Microsoft Store:** estatísticas de conxunto (descargas, países, valoracións e recensións públicas) e informes de erros que recolle Windows segundo a configuración de diagnóstico de cada equipo. Recólleos e trátaos Microsoft segundo a súa declaración de privacidade; a aplicación non engade nada a eses informes.

## Os .md sen anonimizar

No modo **sen anonimizar**, o `.md` conserva os datos persoais do documento orixinal, e o programa avísao. Se o usuario pasa ese `.md` a un servizo de intelixencia artificial en liña, os datos saen do equipo cara a ese servizo: decídeo e faino o usuario, fóra desta aplicación, e réxese polas condicións dese servizo.

## Que se garda no ordenador

A aplicación le unicamente os ficheiros, cartafoles e `.zip` que o usuario lle indica e garda:

- **Os `.md`**, canda o orixinal ou no cartafol de saída que escolla o usuario. O documento orixinal nunca se modifica nin se borra.
- No cartafol **`Documentos\Reductor de tokens`** do usuario:
  - `preferencias.json`: o idioma escollido e se o modo anonimizado revisa cada documento ou é automático.
  - Só se se usa o modo anonimizado, `datos_rexistro`: o **rexistro de correspondencias** entre cada código e a persoa real e a súa **auditoría**, **cifrados**. É o rexistro propio desta aplicación; as persoas que se rexistran nel por primeira vez reciben códigos desde `PERSOA_500001`.
- A **clave de cifrado** do rexistro, no **Administrador de credenciais de Windows**, separada do que cifra, nunha entrada con «reductor-de-tokens» no nome. Se o Administrador de credenciais non estivese dispoñible (ou se o rexistro anterior, do que se copia, xa gardaba a clave nun ficheiro), a clave queda nun ficheiro `clave.key` dentro do cartafol do rexistro: quen teña entón ese cartafol ten tamén a clave.

Se o cartafol Documentos do usuario se sincroniza con OneDrive ou outro servizo na nube, ese servizo copiará tamén estes ficheiros: faino o sistema, non a aplicación. O rexistro viaxa cifrado e a clave non está nese cartafol, agás no caso do ficheiro `clave.key`.

### Se se usou unha versión anterior (ata a 1.3.0)

Esas versións gardaban as preferencias e o rexistro no cartafol **`Documentos\Anonimizador`**, que outra aplicación do mesmo desenvolvedor instalada no equipo pode usar tamén. Desde a 1.4.0:

- Ao abrirse, se aínda non ten preferencias propias, copia das anteriores **só** o idioma e a escolla entre revisar e automático.
- A primeira vez que se anonimiza, se aínda non ten rexistro propio e existe o anterior, **cópiao enteiro** (todas as súas correspondencias e a súa auditoría, tamén as que crease a outra aplicación), comproba que a copia se pode descifrar, garda a mesma clave nunha entrada nova («reductor-de-tokens»), anota a copia na auditoría nova e avisa o usuario. Non copia as revisións pendentes da outra aplicación.
- **Copia, non move:** non borra nin cambia ningún dato do rexistro anterior nin a súa clave. Quedan por tanto **dúas copias** deses datos no equipo.
- A partir da copia cada rexistro segue por separado: as persoas que xa estaban conservan o seu código e unha persoa nova pode recibir un código distinto en cada aplicación.
- Se a copia falla, non se crea un rexistro baleiro nin se anonimiza nada; pódese seguir convertendo sen anonimizar.

### Reverter os códigos

O Reductor de tokens non reverte a anonimización: non amosa que persoa hai detrás de cada código. Pero outra aplicación do mesmo desenvolvedor, nunha versión que admita este rexistro, pode abrilo e reverter os seus códigos se ten acceso ao cartafol e á súa clave (no caso normal, desde a mesma conta de usuario de Windows).

### Como eliminar estes datos

Estes datos **non se borran ao desinstalar** a aplicación, a propósito: sen o rexistro xa non se podería saber a quen corresponde cada código. Para eliminalos, o usuario pode borrar o cartafol `Documentos\Reductor de tokens` e, no Administrador de credenciais de Windows (Credenciais de Windows), as entradas que levan «reductor-de-tokens» no nome. Quen usou unha versión anterior conserva ademais `Documentos\Anonimizador` e as entradas que levan «anonimizador-xuridico»: antes de borralos debe comprobar que ningunha outra aplicación os precisa. Se se borra só o rexistro propio e o anterior segue aí, a seguinte vez que se anonimice volverase copiar.

Para ler un `.zip`, e para preparar os `.csv` das follas grandes, o programa usa un cartafol temporal do sistema que borra ao rematar. Se nun cartafol escollido hai un `.zip`, ábrese tamén (só ese nivel: un `.zip` dentro doutro non se abre, e unha conversión descomprime como moito 2 GiB), e os seus `.md` gárdanse nun cartafol `<nome do zip>-md` ao seu carón.

## Responsabilidade sobre os datos dos documentos

Os documentos que se converten poden conter datos persoais de terceiros. **O usuario (ou a organización para a que traballa) é o responsable do tratamento** deses datos conforme ao Regulamento (UE) 2016/679 (RXPD) e á Lei orgánica 3/2018 (LOPDGDD): decide que documentos converte, en que modo, a quen pasa os `.md` e canto tempo os conserva. O desenvolvedor non accede a eses datos nin os trata por conta de ninguén.

No modo anonimizado, mentres se conserve o rexistro, os `.md` están **seudonimizados** (art. 4.5 RXPD), non anonimizados de forma irreversible. Ademais, ningún sistema automático detecta todos os datos persoais dun documento real: a revisión final correspóndelle ao usuario.

## Menores

A aplicación é unha ferramenta profesional e non está dirixida a menores. Non recolle datos de ninguén.

## Cambios

Calquera cambio desta política publicarase neste mesmo enderezo, coa súa data. Se unha versión futura engadise algunha función que se conecte a internet, esta política actualizarase antes de publicala, indicando que se envía, a quen e cando.
