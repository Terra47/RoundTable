# Memoria

La memoria de RoundTable es pequeña y solo existe con la aprobación del usuario. Evita que la IA repita preguntas y errores, y no sirve para guardar la conversación.

## Reglas
1. Antes de guardar, pregunta, por ejemplo "Me gustaría registrar esto, ¿te parece bien?".
2. Solo lee el archivo de memoria con permiso. Una vez permitida la lectura, hazla una vez por sesión.
3. Guarda solo lo que cambiaría una decisión futura.
4. Anota el motivo de cada elemento, para saber cuándo deja de ser válido.
5. Antes de crear un registro nuevo, comprueba si ya existe algo parecido y actualiza ese.

## Qué vale la pena guardar
Guarda la forma de trabajar del usuario y su nivel técnico, el ancla de diseño junto con lo que aprobó o rechazó, las decisiones del proyecto con sus motivos y los caminos ya descartados, para no volver a sugerirlos.

## Qué no vale la pena guardar
Deja fuera lo que ya está en el repositorio, lo que solo importa para la tarea de hoy y cualquier secreto, como una contraseña, clave o token.

## Formato
Un `memory.md` por persona, con registros cortos.

```
[design] Ancla azul petróleo y blanco hueso, esquinas suaves.
Motivo: rechazó el morado en la primera ronda. Revisar si cambia la marca.
```

## Cuándo proponer
Propón un registro de memoria cuando el usuario apruebe una decisión que importará en sesiones futuras, al final de una etapa y siempre que el usuario lo pida, por ejemplo "propón qué registrar en la memoria". Haz la propuesta corta, en el formato de arriba, con el motivo y lo que se rechazó, y nunca guardes antes del sí.

## Fin de sesión
Antes de un `clear` o de un chat nuevo, la IA ofrece un resumen de traspaso. El formato está en `modules/handoff.md`.
