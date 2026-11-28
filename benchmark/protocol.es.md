# Protocolo de medición

RoundTable afirma que ayuda a gastar menos contexto y a rehacer menos trabajo. Este protocolo sirve para comprobarlo con números, comparando la misma tarea hecha con él y sin él.

## Preparación
Elige una tarea pequeña, bien definida y fácil de verificar, por ejemplo "añadir una página de contacto con un formulario validado". Define por escrito, de antemano, el criterio para dar la tarea por terminada. Prepara un repositorio base en un commit fijo, que será el punto de partida de todas las ejecuciones.

Mantén igual en todas las ejecuciones la herramienta, el modelo, el repositorio base y el texto de la petición inicial. La única diferencia entre las dos condiciones es esta.

- La condición A es sin RoundTable.
- La condición B es con RoundTable, usando el adaptador `CLAUDE.md` (o el mensaje de lectura única de `CORE.md`, si tu herramienta no tiene adaptador).

## Ejecución
Cada ejecución empieza en una sesión nueva, en el mismo commit del repositorio base. Haz al menos tres ejecuciones de cada condición, porque el resultado de una IA varía de una ejecución a otra, y alterna cuál va primero para que el orden no sesgue el resultado.

No ayudes a la IA más allá de lo que exijan la petición inicial y las respuestas a sus preguntas. Si pregunta algo, responde igual en ambas condiciones.

## Qué anotar en cada ejecución
- Tokens de entrada, de salida, de lectura de caché y de escritura de caché, y el costo total, según el panel de uso de la herramienta o del proveedor (en Claude Code, el comando `/usage`).
- Cuántos mensajes tuviste que enviar hasta que la tarea quedó terminada.
- Cuántas veces la IA repitió una corrección que ya había fallado.
- Cuántos cambios fuera del alcance hizo, como archivos tocados o funciones que nadie pidió.
- Cuántas veces releyó un archivo que ya había leído en la misma sesión.
- Si la tarea cumplió el criterio definido de antemano.

Registra todo en `results.csv`, una fila por ejecución.

## Costo hasta que quede correcto
Comprueba tú mismo los criterios de aceptación abriendo el resultado, en lugar de fiarte de lo que dice la IA. Si algún criterio falla, envía una petición de corrección y suma el costo hasta que pase, porque el número que importa es el costo hasta que el trabajo queda correcto, que puede ir bastante más allá de la primera entrega. Una IA que entrega sin probar puede parecer más barata y acabar costando más después.

## Precauciones
RoundTable mismo consume tokens cuando se lee, y ese costo cuenta en la condición B sin descuento. Pocas ejecuciones no prueban nada, así que trata el resultado como un indicio e informa cuántas ejecuciones se hicieron. Los números valen para ese modelo, esa herramienta y esa tarea.

## Cómo informar
Muestra la media y la dispersión de cada condición, junto con el modelo, la herramienta, la fecha y el número de ejecuciones. Publica también los resultados que no muestren ahorro. Si RoundTable no ayuda en algún caso, esa es información útil para mejorarlo.
