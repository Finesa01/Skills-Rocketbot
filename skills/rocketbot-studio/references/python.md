# Python integrado en Rocketbot Studio

Usa esta referencia para código ejecutado dentro de un robot, no como guía para crear un módulo de Marketplace.

## Puente con las variables del robot

Rocketbot proporciona `GetVar("nombre")` para leer una variable y `SetVar("nombre", valor)` para escribirla. Son funciones del entorno de Rocketbot, no de Python estándar. Evita insertar el contenido de una variable dentro del código como texto: lee el valor y valida su tipo. Fuente de las funciones: [Manual oficial de módulos, sección de funciones de Rocketbot](https://docs.rocketbot.com/wp-content/uploads/2020/02/REALIZAR-UN-MODULO-EN-ROCKETBOT.pdf).

**Ejecutar Python** y **Ejecutar archivo Python** son comandos diferentes. Su documentación advierte un alcance distinto al Python habitual: pasa los datos como argumentos a las funciones e importa dentro de ellas las bibliotecas que necesiten. Un `return` devuelve a la función que llama; para entregar el resultado al robot utiliza `SetVar`. Fuentes: [Ejecutar Python](https://docs.rocketbot.com/2023/12/07/ejecutar-python/) y [Ejecutar archivo Python](https://docs.rocketbot.com/2019/05/10/ejecutar-archivo-python/).

Ejemplo para **Ejecutar Python**, con las variables `nombre_cliente` y `nombre_normalizado` creadas en Studio. Se decide convertir a mayúsculas solo para este ejemplo; adapta la transformación al proceso real.

```python
def normalizar_nombre(valor):
    if not isinstance(valor, str):
        raise TypeError("nombre_cliente debe contener texto")
    resultado = " ".join(valor.split())
    if not resultado:
        raise ValueError("nombre_cliente no puede estar vacío")
    return resultado.upper()


entrada = GetVar("nombre_cliente")
salida = normalizar_nombre(entrada)
SetVar("nombre_normalizado", salida)
```

Recomendaciones para adaptar y probar el código:

- Comprueba qué tipo entrega el comando anterior. Un texto JSON y una lista Python requieren tratamientos distintos; usa `json.loads` cuando el contrato sea JSON, no `eval`.
- Conserva formatos de negocio, como identificadores con ceros iniciales. No conviertas todo a número ni sustituyas valores ausentes silenciosamente.
- Si falla una conversión, informa el registro o campo afectado sin exponer datos sensibles. No dejes que el siguiente paso consuma una salida antigua como si acabara de calcularse: controla la ruta de error del flujo.
- Prueba la función de transformación fuera de Rocketbot con entradas válidas e inválidas. Si simulas `GetVar` y `SetVar`, declara que esa prueba valida el código y no la integración real.
- Comprueba en Studio la lectura, la escritura y el comportamiento del robot ante errores cuando tengas acceso al entorno.

## Dependencias y entorno

La documentación de los comandos menciona `Rocketbot/modules/libs` para bibliotecas adicionales. También existen instalaciones y proyectos con diferencias de versiones; identifica el intérprete usado realmente por el robot y la ubicación de sus dependencias antes de dar instrucciones de instalación. No asumas que un `pip install` en la terminal modifica ese entorno. Fuente: [Ejecutar Python](https://docs.rocketbot.com/2023/12/07/ejecutar-python/).

La guía de migración a Rocketbot 2023 documenta un cambio de Python y de arquitectura. Es un dato histórico para diagnosticar compatibilidad, no una especificación de la instalación actual. Fuente: [Actualizar a Rocketbot 2023](https://docs.rocketbot.com/2023/06/29/como-actualizar-a-rocketbot-2023/).
