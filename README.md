# Skills de Rocketbot

Colección portable de **229 skills**: las 228 del archivo `Skills_13072026 (1).zip`, normalizadas al formato de carpetas `nombre/SKILL.md`, y la skill complementaria `rocketbot-studio` con sus referencias y metadatos de interfaz.

Las skills aportan instrucciones al agente. Para crear, consultar o ejecutar robots, el agente necesita además acceso a Rocketbot mediante las herramientas disponibles en su entorno. Este paquete no instala Rocketbot Studio, un servidor MCP, módulos del Marketplace, navegadores, controladores ni licencias.

## Instalación en Codex

Requisitos: Python 3.9 o posterior y Codex. El instalador usa únicamente la biblioteca estándar de Python; no descarga dependencias ni ejecuta el contenido de las skills.

Extrae el paquete o abre su carpeta dentro del repositorio y ejecuta desde ella:

```powershell
python scripts/install.py --check
python scripts/install.py --dry-run
python scripts/install.py
```

Para obtener esta integración directamente desde GitHub:

```powershell
git clone --branch codex/rocketbot-skills-distribution https://github.com/Finesa01/Skills-Rocketbot.git
cd Skills-Rocketbot
python scripts/install.py --check
python scripts/install.py
```

Cuando la integración se fusione en `main`, se podrá clonar la rama predeterminada omitiendo `--branch codex/rocketbot-skills-distribution`.

En un sistema donde Python se llama `python3`, reemplaza `python` por `python3`.

El destino predeterminado es `$CODEX_HOME/skills` si la variable `CODEX_HOME` está definida; en caso contrario, es `~/.codex/skills`. En Windows, `~` corresponde a la carpeta del usuario actual. Para un destino distinto:

```powershell
python scripts/install.py --dest "C:\ruta\codex\skills"
```

Se instala la colección completa para conservar sus referencias entre skills. Una carpeta ya instalada con los mismos archivos se omite. Si existe una carpeta del mismo nombre con contenido diferente, el instalador aborta antes de copiar cualquier skill y muestra el conflicto. Conserva o mueve esa carpeta después de revisar tus cambios y vuelve a ejecutar la instalación. No se reemplazan automáticamente versiones personalizadas.

Tras instalar, inicia una nueva conversación en Codex para que descubra la colección. Si no aparece, reinicia el cliente y comprueba que estés utilizando el mismo `CODEX_HOME` y usuario en ambos procesos. Una instalación correcta copia las instrucciones; no demuestra que las herramientas de Rocketbot estén conectadas.

## Uso

Invoca una skill explícitamente con `$nombre-de-la-skill`, o describe la tarea para permitir su selección automática. Ejemplos para Codex:

```text
Usa $rocketbot-studio para crear un robot de prueba en Rocketbot Studio.
Abre https://quotes.toscrape.com/, consulta la ficha de Albert Einstein
y extrae su nombre y fecha de nacimiento con comandos web nativos.
Utiliza selectores del DOM y esperas por elementos, sin coordenadas de pantalla.
```

```text
Usa $ia-mcp-diagnostico-erros para revisar el fallo del robot indicado.
Consulta su licencia, definición y últimos logs con las herramientas disponibles.
Propón una corrección antes de aplicarla.
```

```text
Usa $rocketbot-native-web para identificar los comandos de navegación,
espera y extracción que corresponden a mi versión de Rocketbot.
```

Puntos de entrada:

| Tarea | Skill |
| --- | --- |
| Crear o depurar flujos en Studio | [rocketbot-studio](skills/rocketbot-studio/SKILL.md) |
| Trabajar con Studio mediante un MCP disponible | [bot-rocketbot](skills/bot-rocketbot/SKILL.md) |
| Diseñar un proceso | [rocketbot-dev-planning](skills/rocketbot-dev-planning/SKILL.md) |
| Usar comandos web nativos | [rocketbot-native-web](skills/rocketbot-native-web/SKILL.md) |
| Diagnosticar errores | [ia-mcp-diagnostico-erros](skills/ia-mcp-diagnostico-erros/SKILL.md) |
| Saturn Studio o Nexus | [saturn-rocketbot](skills/saturn-rocketbot/SKILL.md), [nexus-rocketbot](skills/nexus-rocketbot/SKILL.md) |

Consulta el [catálogo completo](CATALOG.md) para módulos y skills de apoyo. Se conserva el idioma original de cada documento, principalmente portugués; los ejemplos de esta guía están en español.

## Conexión con Rocketbot

Si tu proveedor te entrega un servidor MCP, instálalo siguiendo sus instrucciones y verifica la conexión con:

```powershell
codex mcp list
```

Comprueba en la sesión que las herramientas necesarias realmente existan y estén habilitadas. Los nombres citados en las skills son referencias del entorno de origen y pueden variar por versión. La URL del editor de Studio, por ejemplo `http://localhost:5000`, no es por sí sola un endpoint MCP. Este paquete no incorpora un servidor MCP ni modifica su configuración.

Cuando no exista MCP, la skill `rocketbot-studio` también puede guiar el trabajo con las exportaciones, interfaces o herramientas locales que estén disponibles y autorizadas. Verifica los esquemas de comandos contra la instalación de destino. Los informes históricos incluidos no certifican versiones nuevas.

Para robots web, los selectores DOM eliminan la dependencia de las dimensiones de pantalla, pero se siguen necesitando una versión compatible de Studio, navegador/controlador, conectividad y los módulos empleados por el flujo.

## Contenido y mantenimiento

```text
skills/                Una carpeta completa por skill
scripts/install.py     Validación e instalación sin dependencias externas
scripts/build.py       Actualización del manifiesto y construcción del ZIP
tests/                 Pruebas aisladas del instalador
manifest.json          Inventario de archivos y sus hashes SHA-256
sources.json           Procedencia y transformaciones de cada skill
CATALOG.md             Índice completo
ATTRIBUTION.md         Procedencia y avisos de distribución
```

Después de editar una skill, conserva la igualdad entre su carpeta y el campo `name` de su `SKILL.md`. Usa minúsculas, números y guiones. Conserva `description`, los archivos auxiliares y los enlaces relativos.

`--update-manifest` normaliza los archivos de texto de las skills a saltos de línea LF y actualiza los hashes y tamaños tanto en `manifest.json` como en `sources.json`, conservando sus atribuciones. Esto evita diferencias de integridad entre clones de Windows y Linux.

```powershell
python scripts/build.py --update-manifest
python scripts/install.py --check
python -m unittest discover -s tests -v
python scripts/build.py
```

El último comando genera `dist/rocketbot-skills-1.0.0.zip`. El ZIP contiene el paquete y su instalador, por lo que el destinatario puede extraerlo e instalarlo sin disponer del ZIP original ni de una copia de la instalación del autor. Comparte el archivo generado o la revisión del repositorio que lo contiene junto con sus avisos de procedencia.

El workflow [Validate and package skills](https://github.com/Finesa01/Skills-Rocketbot/actions) ejecuta la validación, las pruebas y la construcción del ZIP en Windows y Linux con Python 3.9 y 3.13. Cuando finaliza correctamente, adjunta `rocketbot-skills` como artefacto de esa ejecución en GitHub Actions. La configuración usa las acciones oficiales [checkout](https://github.com/actions/checkout), [setup-python](https://github.com/actions/setup-python) y [upload-artifact](https://github.com/actions/upload-artifact).

Los hashes comprueban consistencia con el manifiesto; no constituyen una firma del publicador. El instalador no necesita ni recopila credenciales. Las pruebas deben utilizar directorios temporales, nunca la carpeta personal de skills.
