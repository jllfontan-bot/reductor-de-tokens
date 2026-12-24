# Instaladores, paquete da Store e scripts de arranque

Orixe versionada de todo o que se entrega para que alguén sen coñecementos técnicos poida instalar e usar o
Reductor de tokens. Os paquetes levan dentro Python, Tesseract (OCR) e todas as librarías: na máquina de destino non
se descarga nada.

```
./instalador/crear-paquetes.sh [windows|msix|mac]
```

| Obxectivo | Que sae | Precisa (ademais de `curl`, `zstd` e `python3` con pip) |
|---|---|---|
| `msix` | `build/msix/`, o cartafol do paquete da Microsoft Store | Pillow |
| `windows` (por defecto) | `Reductor-de-tokens-Instalador-<VERSION>.exe` | `makensis` (paquete `nsis`) |
| `mac` | `reductor-de-tokens-instalacion-<VERSION>-mac.zip` | o paquete de Python `macholib` |

Nos instaladores clásicos `<VERSION>` = `AAAAMMDD-<commit curto>[-suxo]` (`-suxo` se o repositorio tiña cambios sen
commitear). O paquete da Store leva a versión do ficheiro `VERSION` (`a.b.c` → `a.b.c.0`).

Todo o que se descarga (Python portátil, Tesseract, modelo e wheels) queda en `build/cache/` (ignorado por git) e
reutilízase. Con `ANONIMIZADOR_BUILD=<cartafol>` o traballo faise fóra do repositorio. Os paquetes de Python van
coas versións fixadas en `PAQUETES_COMUNS`; ao cambiar a lista, o cartafol de wheels descárgase de novo.

Con caché xa chea pódese montar sen rede, resolvendo os wheels desde un cartafol local (outro distinto do de
`build/cache/wheels/`): `PIP_NO_INDEX=1 PIP_FIND_LINKS=<cartafol cos .whl> ./instalador/crear-paquetes.sh msix`.

## O árbore de Windows (`build/staging-windows/`)

Común ao paquete da Store e ao instalador clásico; a máquina de destino **non executa pip nin crea ningún venv**.

- `runtime/python/` — Python portátil (python-build-standalone) coas librarías xa desempaquetadas en
  `Lib/site-packages` (`bundle/montar_site_packages.py`; `odfpy` e `proxy_tools`, que só existen coma sdist,
  convértense antes a wheel).
- `runtime/tesseract/` — Tesseract coas súas bibliotecas e `tessdata`.
- `anonimizador-xuridico/` — código (`src/`; o paquete de Python chámase `anonimizador`, ver `MOTOR.md`), `config/`,
  exemplos e licenzas. O nome do cartafol é interno: figura no `.vbs`, no `.nsi`, en `montar_msix.py` e en `msix.yml`.
- `docs/` — o manual (`10-*.pdf`, galego e castelán).
- `Iniciar-Conversor.vbs` e `conversor.ico`.

## Microsoft Store (MSIX)

`msix/montar_msix.py` copia o árbore a `build/msix/` sen o `.vbs` e engade o `.pth` que fai importable o código,
`AppxManifest.xml` (de `AppxManifest-conversor.xml`, coa identidade que deu Partner Center), as iconas e o manual.
O manifesto lanza `pythonw.exe -m anonimizador.arranque_conversor`.

O `.msix` faise en Windows co fluxo `.github/workflows/msix.yml`, que **só se lanza cunha etiqueta `msix-v*`**:
monta o cartafol en Linux, precompila o Python en Windows, comproba as importacións e empaqueta con `makeappx`. Saen
o `.msix` sen asinar (para a Store) e unha copia asinada cun certificado de proba (para instalala nunha máquina de
probas).

## Instalador clásico de Windows

`windows/xerar_arbore_nsh.py` converte o árbore na lista de `File` de NSIS e `windows/instalador-conversor.nsi`
(MUI2) compila o `.exe`. `INSTALADOR_PROBA=1` xera un `.exe` sen compresión en `build/proba/`, para iterar rápido.

- Instalación por usuario, sen UAC, en `%LOCALAPPDATA%\Programs\ConversorIA`, con accesos no menú Inicio e entrada
  en «Aplicacións instaladas».
- Os accesos executan `wscript.exe Iniciar-Conversor.vbs`, que fixa Tesseract e `PYTHONPATH` só para ese proceso e
  abre a pantalla sen consola.
- Reinstalar enriba funciona: se o programa está aberto avisa e péchao (`windows/pechar-programa.ps1`).
- Desinstalar borra só o que puxo a instalación. O rexistro e as preferencias (`Documentos\Anonimizador`, compartidos co
  Anonimizador xurídico) non se tocan.
- O `.exe` non vai asinado: SmartScreen avisa antes de executalo.
- Con Smart App Control (Control intelixente de aplicacións de Windows 11) activado, os binarios sen sinatura dependen da reputación de cada hash na nube de Microsoft: comprobado o 04/12/2026 no portátil MSI, SAC bloqueou o `.exe` do Anonimizador 1.2.2 enteiro e, no Reductor 1.4.2 instalado co seu `.exe`, o `runtime/tesseract/bin/archive.dll` (OCR), mentres que o `archive.dll` dunha compilación anterior de conda-forge (mesma libarchive 3.8.11, outro hash) pasaba. Dende decembro de 2026 o `tesseract` de Windows vai fixado (`bundle/tesseract-win-64.txt`, os mesmos paquetes ca no Anonimizador 1.2.3): antes, cada build podía cambiar ese hash. O paquete da Store funciona porque Microsoft o reasina; un MSIX asinado co certificado de proba tamén se bloquea. Solucións: certificado Authenticode dunha CA pública (OV) para asinar `.exe` e `.dll`, ou indicar que con SAC só vale a Store (o que fan a guía 02 e o LEEME do portátil).
- A xanela usa Microsoft Edge WebView2 (vén con Windows 11); se falta, o instalador avísao.

`windows/xerar_icona.py` xera `conversor.ico` e `asistente-conversor.bmp` (van versionados).

## Mac

`mac-conversor/instalar-mac.command` crea un `.venv` cos wheels do paquete (sen internet) e
`mac-conversor/Iniciar-Conversor.command` abre o programa. Sen asinar nin notarizar.
