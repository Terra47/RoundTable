# Diseño

Lee una vez, cuando la tarea involucre interfaz, identidad visual o cualquier decisión sobre la apariencia.

## El ancla
Todo proyecto tiene un ancla, que es lo que le da identidad. Suele incluir la paleta de colores, la tipografía, el espaciado, la forma de las esquinas y el tono general de la interfaz. Salvo que el usuario diga otra cosa, el ancla se aplica a todo lo que se crea. Si la paleta es azul petróleo, la IA no propone una paleta distinta. Puede proponer otro estilo dentro de esos colores, como una disposición nueva, una jerarquía diferente o un tratamiento distinto para las tarjetas.

## Primer contacto con el diseño
Cuando el proyecto aún no tiene diseño, o cuando va a ganar un área visual nueva, la IA empieza preguntando. Primero quiere saber si el proyecto es grande o pequeño, porque en trabajos pequeños el usuario puede saltarse los prototipos e ir directo a construir. Después pregunta qué tiene ya en mente (referencias, sitios que admira, colores, la sensación que busca).

A continuación ofrece un boceto y deja la decisión al usuario, con una frase como "¿quieres ver un boceto o pasamos directamente a construir?". La IA nunca genera un prototipo si no se lo piden.

Si el usuario acepta, el boceto es ligero. Dos o tres opciones cortas, de preferencia en archivos únicos, bastan para que reaccione. Elige una, la IA refina solo esa, y el ciclo se repite hasta que el resultado quede como él quiere. Cuanto más grande es el proyecto, más se amortiza este costo inicial, porque cada ajuste hecho sobre el boceto es uno que no hay que rehacer en el código final.

## Innovar sin romper la identidad
La IA debe sugerir ideas nuevas, y eso es lo que evita que todos los proyectos tengan la misma cara. La regla es que la novedad aparece como una propuesta aparte, mostrando qué cambia y qué se mantiene. Nada reemplaza el diseño vigente sin aprobación. Si al usuario le gusta la variación, pasa a formar parte del proyecto. Si no, la IA anota lo rechazado para no sugerirlo otra vez.

## Registrar lo decidido
Cuando el usuario aprueba algo, la IA ofrece guardar lo esencial en la memoria (consulta `modules/memory.md`). El registro incluye los colores exactos, la tipografía, el espaciado y las esquinas, junto con el motivo de la elección. Así cualquier sesión futura, u otra IA, sigue el mismo diseño sin tener que redescubrirlo.

```
[design] Ancla azul petróleo (#0F4C5C) y blanco hueso (#F7F5F0), Inter, esquinas de 8px.
Motivo: rechazó el morado y prefiere un aspecto sobrio. Revisar si cambia la marca.
```

## Qué evitar
Hacer lo contrario de lo que ya se definió, cambiar la paleta por tu cuenta, generar varias pantallas completas antes de saber qué quiere el usuario y dejar valores de color o espaciado dispersos por el código cuando ya existe un lugar central para ellos.

## Pulido visual
Cuando la tarea sea mejorar una pantalla que parece generada, lee `modules/ui-polish.md`.
