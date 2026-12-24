# Studio: ejecución, diagnóstico y fuentes

Fuentes oficiales consultadas el 22 de diciembre de 2026. Las fechas de las páginas y sus versiones no indican la versión instalada del usuario. Verifica la documentación aplicable cuando cambien comandos o formatos.

## Variables y subrobots

En la pestaña Variables, los nombres son únicos dentro del robot. El campo **Tipo** describe cómo se maneja o presenta el valor; no garantiza un tipo de dato Python. **Limpiar** puede restablecer el valor predeterminado. Eliminar una variable no elimina las referencias que mantienen los comandos: revísalas al renombrar o borrar. Fuente: [Pestaña variables](https://docs.rocketbot.com/2024/05/30/pestana-variables/).

El comando **Ejecuta otro script Rocketbot** permite llamar robots de la misma base con herencia de variables. Una variable declarada con el mismo nombre en el hijo puede reemplazar el valor heredado. Al investigar un valor inesperado, compara el valor antes de la llamada, la inicialización del hijo y el valor al regresar. Define qué variables recibe y modifica cada hijo. Fuente: [Ejecuta otro script Rocketbot](https://docs.rocketbot.com/2019/05/13/ejecuta-otro-script-rocketbot/).

## Exportaciones e importaciones

| Necesidad | Formato y cuidado documentados |
| --- | --- |
| Compartir un solo robot | La exportación JSON contiene el robot activo. |
| Conservar padre e hijos | Exportar a DB desde el principal. |
| Transportar las dependencias utilizadas | Revisar la opción «Incluir módulos». |
| Continuar editando | Conservar una exportación normal; la exportación de producción se destina a ejecución y no permite editarla en Studio. |

Fuente: [Cómo exportar un robot](https://docs.rocketbot.com/2024/01/26/como-exportar-un-robot/).

La guía de importación distingue **Cargar DB de Proyecto** desde Inicio y cargar JSON desde el Dashboard de un robot nuevo. Confirma las etiquetas en la versión del usuario. Fuente: [Cómo importar un robot](https://docs.rocketbot.com/2024/01/26/como-importar-un-robot/).

Estas guías no establecen por sí solas un esquema JSON completo y versionado. Trabaja sobre una exportación real si debes editar un archivo. Un JSON sintácticamente válido no demuestra que Studio lo pueda importar. Comprueba la importación y las referencias a subrobots en una copia de prueba cuando haya acceso autorizado.

## Versiones y módulos

La guía **Iniciar un proyecto** declara que aplica a Studio 2024.05.28 o superior y explica cambios respecto a 2023. Describe carpetas de proyecto como `modules`, `logs` y `robots`, además del registro de módulos y versiones en `package.json`. Inspecciona el proyecto antes de asumir una estructura global. Fuente: [Iniciar un proyecto en Studio](https://docs.rocketbot.com/2024/06/04/iniciar-un-proyecto-en-studio/).

La instalación tradicional de módulos usa `Rocketbot/modules` y la sección **Mods**. No mezcles esas instrucciones con un proyecto de otra versión sin comprobar dónde busca sus módulos. Fuente: [Instalar un módulo](https://docs.rocketbot.com/2019/08/21/instalar-un-modulo-en-rocketbot/).

Para una dependencia de Python, consulta [Python integrado](python.md). No deduzcas la versión del intérprete ni su arquitectura a partir del Python disponible en la terminal.

## Comprobaciones dirigidas por el fallo

Las siguientes son recomendaciones de diagnóstico; no son nombres de comandos de Studio.

| Síntoma | Evidencia útil | Prueba acotada |
| --- | --- | --- |
| Variable vacía o valor anterior | Valor predeterminado, pasos de inicialización, salida del comando y llamada al hijo | Ejecutar el bloque con una entrada conocida y observar antes/después. |
| Un elemento web no aparece | Selector real, ventana/pestaña, iframe si existe y estado de carga | Comprobar el contexto y esperar una condición concreta con límite. |
| Excel o un archivo falla | Ruta efectiva, existencia, permisos, bloqueo, hoja/rango y valor devuelto | Usar una copia pequeña y comprobar lectura y guardado. |
| Error en Python | Mensaje completo, tipos de entrada, intérprete y dependencia afectada | Probar la transformación por separado y después el puente con Studio. |
| Duplicados al reanudar | Identificador de negocio, comprobante del destino y punto de interrupción | Simular un elemento ya completado y uno pendiente. |
| Funciona en un equipo y no en otro | Versión de Studio, módulos, rutas, arquitectura y contexto de usuario | Comparar la dependencia relacionada con el primer error. |

Para buscar otro comando, empieza por [Rocketbot Docs](https://docs.rocketbot.com/) y verifica la página concreta del producto y del módulo. Si la documentación no resuelve una diferencia de versión, presenta esa incertidumbre y trabaja con la evidencia de la instalación.
