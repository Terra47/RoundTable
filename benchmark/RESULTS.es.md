# Resultados en detalle

[English](RESULTS.md) · [Português](RESULTS.pt-BR.md)

Todas las pruebas se ejecutaron en Claude Code (aplicación de escritorio) con Sonnet 5.5, en tareas pequeñas y con muy pocas ejecuciones. Los cinco primeros costos se leyeron del comando `/usage`. Los siguientes están estimados a partir del conteo de tokens, con precios ajustados a las ejecuciones anteriores. Los números en bruto están en los archivos CSV de esta carpeta, y `protocol.es.md` explica cómo repetir las pruebas con tu herramienta.

## Resumen

| Prueba | Qué se comparó | Ejecuciones | Resultado |
|---|---|---|---|
| Costo en una tarea pequeña | Sin RoundTable y con el primer núcleo | 2 y 3 | El primer núcleo costó cerca de un 73% más |
| La regla de la comprobación barata | Sin RoundTable y con el núcleo modificado | 2 y 2 | Cerca de un 12% más, estimado |
| Tres chats seguidos | Sin y con, pegando un resumen de traspaso | 1 y 1 | Las dos mantuvieron las preferencias, con un costo parecido |
| Integración con unslop | Con unslop y con la lista de comprobación rápida | 3 en total | Las dos mejoraron la página, y algunos comportamientos variaron |
| Memoria | Pedir a la IA que proponga qué registrar | 1 | Propuso y guardó correctamente |

Ninguna es lo bastante grande como para ser una conclusión. Léelas como indicios.

## 1. Costo en una tarea pequeña

La tarea era añadir una página de contacto a un sitio de dos páginas. Hice dos ejecuciones sin RoundTable y tres con la primera versión del núcleo. Las ejecuciones sin él costaron US$ 0,19 y 0,23. Las ejecuciones con él costaron US$ 0,34, 0,36 y 0,39, es decir, cerca de un 73% más en promedio.

Casi todo el costo extra vino del número de turnos, ya que leer los archivos pesa poco. Con RoundTable la IA probó la página en un servidor local y en un navegador, y cada llamada a una herramienta hace que se lea de nuevo todo el contexto. A cambio, entregó un resultado probado y dijo qué no había comprobado, mientras que las ejecuciones sin él no probaron nada. No sé si esa verificación evita defectos que compensen el costo, porque en ninguna de las cinco ejecuciones se detectó un error del producto. Datos: `results.csv`.

## 2. La regla de la comprobación barata

Después de la primera prueba, el núcleo pasó a pedir la comprobación más barata que demuestre el resultado y a no hacer preguntas cuando nada bloquea el siguiente paso. Ejecuté dos sesiones más con esa versión. Costaron unos US$ 0,25 y 0,22 estimados, cerca de las ejecuciones sin RoundTable (0,19 y 0,23). La IA leyó el núcleo y un módulo, verificó solo la sintaxis del script y dijo que no había abierto la página.

Estas dos ejecuciones tienen reservas. Se iniciaron con la herramienta de sesiones de la aplicación, que añade texto al primer mensaje. Una de ellas hizo un commit por su cuenta. El costo se estima a partir de los tokens y no se leyó de `/usage`. Dos ejecuciones son una muestra pequeña. Después se añadió al núcleo una línea que prohíbe commits, pushes y publicaciones sin que el usuario lo pida, y esa versión no se ha medido. Datos: `results.csv`, condición `B-new-core`.

## 3. Tres chats seguidos

Las mismas tres tareas (una página de inicio, una página Sobre y una página de contacto) se hicieron en tres chats nuevos, con las preferencias dadas solo en el primero: sin sombras, sin degradados y botones rectos. Hice una ejecución sin RoundTable y una con él, pegando un resumen de traspaso entre los chats.

| | Sin RoundTable | Con RoundTable |
|---|---|---|
| Infracciones de las preferencias en el CSS (comprobadas por un script) | 0 | 0 |
| Volvió a preguntar algo ya respondido | No | No |
| Costo estimado de los tres chats | unos US$ 0,73 | unos US$ 0,76, incluidos dos resúmenes de traspaso |
| Coherencia entre las tres páginas | La página de contacto salió con un encabezado y un fondo distintos | Las tres páginas coincidieron |
| Commit hecho sin que se pidiera | Sí, en el último chat | No |

Sin RoundTable, la IA podía leer el CSS que ella misma había escrito, y eso llevaba las preferencias. La memoria nunca se ejercitó, porque la IA no propuso guardar nada, así que solo se probó el resumen de traspaso. Una ejecución por condición, iniciada con la herramienta de sesiones de la aplicación y con respuestas guionizadas, no basta para concluir nada. Datos: `results-multisession.csv`.

## 4. La integración con unslop

[unslop](https://github.com/heydamir/unslop) es una skill de Damir Sokolovsky, y el módulo `ui-polish.md` indica a la IA que la ofrezca cuando una pantalla necesita pulido visual. Lo probé tres veces, con unslop copiado al proyecto como skill.

En la primera prueba, la IA leyó el módulo, auditó una página de prueba construida con los vicios habituales de interfaz generada por IA, ofreció unslop y esperó una respuesta. Tras el sí, ejecutó unslop y rediseñó la página sin instalar nada ni usar servicios de imagen. No ofreció registrar en la memoria las nuevas decisiones de diseño, que es lo que pide el módulo.

Después ajusté el módulo y repetí la prueba dos veces.

| | Con unslop | Con la lista rápida |
|---|---|---|
| Costo estimado | US$ 0,56 | US$ 0,38 |
| Resultado | Una página más rica, con una vista previa del producto | Una página sobria, con la disposición todavía centrada |
| Cómo ofreció la elección la IA | Empujó hacia unslop | De forma neutral |
| Ofreció registrar decisiones en la memoria | No | A medias |
| Instaló algo | No | No |

Es decir, la oferta fue neutral en una ejecución y orientada en las otras, y la oferta de memoria quedó incompleta o ausente, así que esos dos comportamientos todavía no son estables. Datos: `results-unslop.csv`.

## 5. Memoria

En las pruebas anteriores, la IA rara vez propuso guardar algo por su cuenta. En una prueba extra le pedí, en una sesión que acababa de terminar un rediseño, que propusiera qué registrar en la memoria. Propuso una entrada corta en el formato del módulo de memoria, con los colores, la tipografía, el espaciado y las esquinas, el motivo de la elección, lo que se rechazó y una condición para revisarlo. Dijo que solo guardaría con un sí. Tras el sí, guardó exactamente ese texto en un archivo `memory.md` en la raíz del proyecto, y no hizo commit.

Esto se probó una vez. Sugiere que pedir la memoria funciona, y que esperar a que la IA la proponga no funciona.

## 6. El modelo de costo

`cost_model.py` es un modelo aproximado de una sesión con caché. Una versión anterior preveía que RoundTable añadiría entre un 3% y un 9%. Subestimó el efecto porque suponía un prefijo de contexto de 15.000 tokens, cuando el real en estas pruebas rondaba los 86.000. Ahora usa un prefijo mayor y todavía no incluye los turnos extra de la verificación, así que úsalo para tus propios números hipotéticos y no como pronóstico.

## Lo que estas pruebas no pueden decirte

- Si RoundTable ahorra dinero. Es un intercambio de costo por previsibilidad, y las primeras mediciones mostraron un costo mayor.
- Cómo se comporta en un proyecto grande, donde el código no lo lleva todo por sí solo. Todas las tareas aquí eran pequeñas.
- Cómo se comporta con modelos más débiles, o en Codex y Cursor. Solo se probó Claude Code.
- Cuánto varían los resultados de una ejecución a otra. Cada condición tiene entre una y tres ejecuciones.
