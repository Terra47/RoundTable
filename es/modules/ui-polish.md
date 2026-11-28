# Pulido visual

Lee una vez, cuando la tarea sea mejorar el aspecto de una pantalla o cuando una pantalla parezca generada.

## Comprueba con el ancla
Antes de cambiar nada, mira la pantalla y responde estas preguntas. Cada "no" es un hallazgo que debes comunicar al usuario.
1. ¿Todo color viene del ancla, o se colaron acentos extra, degradados y brillos?
2. ¿Hay una escala de espaciado que se repite, o cada bloque usa sus propios valores?
3. ¿Los íconos y las etiquetas pertenecen a un conjunto coherente, o hay emojis y estilos mezclados?
4. ¿El texto habla de este producto, o serviría para cualquier producto?
5. ¿Hay un lugar que lleva el énfasis, o todo compite por la atención?
6. ¿Cada efecto (sombra, desenfoque, movimiento) tiene un motivo?

## Qué hacer con los hallazgos
Enumera lo que encontraste y dónde, agrupado por tema, y propón las correcciones antes de editar. Cambia un grupo a la vez, yendo de la estructura (espaciado, disposición) a los detalles (color, íconos, texto). Si la pantalla ya pasa las preguntas, dilo y detente, porque forzar cambios en una pantalla buena también es un error. Las correcciones siguen el ancla, y cualquier cosa que cambie el ancla es una propuesta para el usuario. Cuando termine el trabajo, ofrece registrar en la memoria las decisiones que definen el ancla (colores, tipografía, espaciado, esquinas), como se describe en `modules/memory.md`, y espera el sí.

## Usar unslop
unslop es una skill aparte, de Damir Sokolovsky, que audita y rediseña interfaces con aspecto de generadas por IA, con mucha más profundidad que este módulo. Si está disponible en la sesión (`/unslop` en Claude Code, `$unslop` en Codex), ofrécelo como una elección entre las preguntas rápidas de arriba y una pasada completa de unslop, di en una frase qué aporta cada camino, no orientes la respuesta y espera el sí del usuario. Si no está disponible, avisa de que existe (https://github.com/heydamir/unslop), no instales nada sin permiso y usa las preguntas de arriba. Cuando unslop termine, devuelve los cambios al ancla y ofrece registrar en la memoria cualquier decisión nueva.

unslop usa la licencia CC BY 4.0. Este módulo se escribió de forma independiente y no copia su texto.
