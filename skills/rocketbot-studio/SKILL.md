---
name: rocketbot-studio
description: "Crea, modifica y depura robots RPA en Rocketbot Studio: flujos, variables, subrobots, automatización web y de escritorio, archivos y Python integrado. Úsala cuando el usuario trabaje explícitamente con Rocketbot Studio o aporte un robot suyo; no para RPA genérica ni otros productos llamados Studio."
---

# Rocketbot Studio

Ayuda a construir y corregir robots que el usuario pueda reproducir en su instalación. Responde en el idioma del usuario; conserva los nombres reales de comandos, parámetros y variables.

## Contexto y evidencia

- Aprovecha el proceso descrito, los archivos del proyecto, los errores y las capturas aportadas. Pregunta solo por información que cambie la solución: entrada, resultado esperado, paso que falla o versión y módulo cuando afecten compatibilidad. No exijas un cuestionario completo para empezar.
- Antes de editar o proponer cambios específicos sobre un robot existente, identifica el robot principal, los subrobots relevantes, las variables de entrada/salida y el comando afectado. Si falta evidencia, avanza con un diseño conceptual y supuestos explícitos.
- Usa los comandos y formatos observados en esa instalación o confirmados en documentación oficial. Las etiquetas pueden variar por versión e idioma. Si no está verificado el nombre exacto, describe la operación como propuesta, sin presentarla como un comando disponible.
- Consulta [Studio: ejecución, diagnóstico y fuentes](references/studio.md) al trabajar con subrobots, exportaciones, errores o compatibilidad. Consulta [Python integrado](references/python.md) solo si el flujo usa Python.
- Distingue Rocketbot Studio de Saturn Studio, Nexus y otros productos. Verifica que una fuente y su versión correspondan al entorno solicitado.

## Crear o modificar un flujo

1. Define el criterio observable de éxito y las entradas, salidas y excepciones relevantes. Conserva el alcance y las convenciones del robot existente.
2. Descompón el proceso en bloques comprensibles; usa subrobots cuando permitan reutilizar o probar una parte con un contrato claro de variables. Evita dividir pasos triviales sin beneficio.
3. Presenta los pasos con el detalle necesario para construirlos en Studio. Una tabla puede incluir: orden, comando/módulo verificado u operación propuesta, parámetros, variables de salida y resultado esperado. No fuerces una tabla para una corrección breve.
4. Inicializa las variables necesarias, define sus tipos esperados y valida los datos al entrar al flujo. Aclara cuándo un comando recibe un literal, una referencia a variable o una expresión; no supongas que todos evalúan de la misma manera.
5. En web o escritorio, usa selectores o identificadores que hayan sido observados. Prefiere esperas por estados verificables y tiempos límite; reserva coordenadas e imágenes para interfaces que las necesiten y registra sus supuestos de ventana, escala y resolución.
6. Para acciones que crean registros, envían información o cambian estados, define cómo comprobar el resultado antes de repetirlas. Limita los reintentos a fallos transitorios; no repitas todo el flujo si algunos pasos ya terminaron.
7. Propón la prueba mínima que demuestre el cambio: un caso normal y las excepciones que puedan alterar el resultado. Si hay procesamiento por lotes o reanudación, incluye un caso con elementos ya procesados.

Prefiere los comandos de Rocketbot adecuados al proceso. Añade Python cuando simplifique una transformación o resuelva una necesidad concreta, sin trasladar innecesariamente todo el robot a un script.

## Depurar

- Pide o examina el mensaje completo de error, el comando exacto, sus parámetros sin secretos y el valor/tipo de las variables implicadas. Separa los hechos observados de las hipótesis.
- Localiza la primera divergencia entre resultado esperado y real. Reproduce el bloque mínimo con datos de prueba; no ejecutes un robot completo con efectos externos solo para investigar.
- Comprueba lo que corresponda al fallo: variable sin inicializar, conversión de tipo, rutas o archivos bloqueados, dependencia ausente, selector o contexto incorrecto, sincronización, o contrato entre robots.
- Usa los registros y controles de ejecución disponibles en la versión instalada. No asumas que una función de depuración de otra versión existe.
- Aplica el cambio mínimo y comprueba la salida del bloque y su siguiente consumidor. No ocultes una excepción marcando éxito, devolviendo una lista vacía o continuando el lote sin registrar qué falló.
- Si falla un envío o una confirmación después de pulsar el botón, verifica el estado de destino antes de reintentar. Cuando no se pueda conocer el resultado, detén esa operación y explica qué evidencia falta.

## Archivos, ejecución y entrega

- Si hay un proyecto real, conserva el original antes de editar y modifica únicamente los elementos necesarios. Sigue su formato observado y preserva los campos que no comprendas.
- No inventes un JSON importable ni el esquema de una base de datos de Rocketbot. Para producir un archivo importable, parte de una exportación real compatible o de un esquema oficial aplicable. Si falta, entrega el flujo reproducible y pide la exportación necesaria para convertirlo.
- No instales módulos ni paquetes ni cambies la instalación por defecto: primero identifica la dependencia que falta y el entorno Python de Rocketbot. Realiza los cambios dentro del alcance autorizado.
- Una solicitud de diseñar o depurar no autoriza por sí sola una ejecución con efectos reales en otros sistemas. Usa datos de prueba y respeta las autorizaciones ya dadas, sin pedirlas de nuevo.
- Mantén credenciales fuera del código y de los registros; usa los mecanismos disponibles en el entorno del usuario. Documenta nombres de variables de configuración, sin sus valores secretos.
- Al entregar, indica el flujo o cambio concreto, dónde configurarlo, qué comprobaste y qué falta probar en Rocketbot. Distingue revisión estática, prueba local de Python y ejecución real en Studio; no declares probado un robot que no ejecutaste.

Esta skill aporta instrucciones y referencias. Para controlar Studio necesita herramientas y acceso disponibles en la sesión; su instalación no crea una conexión con Rocketbot.
