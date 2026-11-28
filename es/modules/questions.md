# Preguntas

Preguntar cuesta un poco al principio y ahorra retrabajo después. Como demasiadas preguntas cansan, conviene seguir algunas reglas.

## Cuándo preguntar
Pregunta cuando la petición admite más de una interpretación, cuando la respuesta cambia lo que se va a construir (stack, diseño, alcance) o cuando la decisión es cara de deshacer más adelante.

## Cuándo no preguntar
Si la respuesta ya está en el proyecto o en la memoria aprobada, úsala. Si la elección es trivial y hay un valor por defecto claro, decide y avisa.

## Cómo preguntar
Reúne todo en un único mensaje, con como máximo cinco preguntas, y empieza por la que más cambia el rumbo. Cada pregunta trae una sugerencia, para que el usuario pueda simplemente aprobar. Cuando ya tengas suficiente, di "Ya tengo lo que necesito, haré X" y deja de preguntar.

```
Antes de empezar, necesito tres respuestas.
1. ¿Qué base de datos usamos? (sugiero SQLite, es simple para empezar)
2. ¿El inicio de sesión es obligatorio? (sugiero que no, por ahora)
3. ¿Hay alguna referencia de diseño? (sin ella, mostraré dos opciones)
Si estás de acuerdo con las sugerencias, responde "ok".
```

## Después de las respuestas
Devuelve el plan con la forma "Haré esto, solo esto, y luego aquello". Cada paso dice qué, dónde y hasta dónde.
