# Traspaso de sesión

Una sesión nueva empieza sin recordar nada. Para que el trabajo continúe sin que el usuario tenga que explicarlo todo otra vez, la IA prepara un resumen corto antes de que termine la sesión. El usuario pega ese resumen al inicio de la siguiente.

## Cuándo ofrecerlo
La IA ofrece el resumen cuando el usuario dice que va a hacer `clear` o abrir un chat nuevo, cuando la conversación se alarga tanto que la IA empieza a perder el hilo, y siempre que el usuario lo pida. El usuario decide si se genera el resumen.

## Qué incluye
El resumen cabe en unas quince líneas y recoge el objetivo del proyecto, dónde estamos, lo que ya se decidió y por qué, lo pendiente, el siguiente paso y los archivos que importan para él. También incluye lo que no debe repetirse, como los enfoques que fallaron o se rechazaron.

## Qué se queda fuera
Trozos enteros de código, el historial de la conversación, intentos que no llevaron a nada y cualquier secreto, como una contraseña, clave o token. Si el código está en el repositorio, el resumen solo señala el archivo.

## Plantilla
```
Proyecto: tienda de camisetas en Next.js
Estamos en: página de producto lista, falta el carrito.
Decidido: pagos con Stripe (menos código que la alternativa); ancla de diseño azul petróleo.
Pendiente: carrito, checkout, correo de confirmación.
Siguiente paso: crear el componente del carrito en src/components/Cart.tsx.
No repetir: el intento de usar contexto global para el carrito, que causó demasiados re-renderizados.
```

## En la sesión siguiente
El usuario pega el resumen con una orden como "Lee este resumen una vez y continúa desde el siguiente paso". La IA confirma en una frase lo que entendió y empieza. Si el resumen llega junto con `CORE.md`, la IA lee ambos una vez y no vuelve a ellos.
