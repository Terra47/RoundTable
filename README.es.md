<p align="center">
  <img src="docs/images/banner.es.svg" alt="RoundTable. Trabaja con tu IA de forma ordenada." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="Licencia: CC BY-NC 4.0" src="https://img.shields.io/badge/licencia-CC%20BY--NC%204.0-0F4C5C"></a>
  <a href="https://github.com/Terra47/RoundTable/releases"><img alt="Última versión" src="https://img.shields.io/github/v/release/Terra47/RoundTable?color=0F4C5C"></a>
  <img alt="Idiomas: inglés, portugués y español" src="https://img.shields.io/badge/idiomas-EN%20%C2%B7%20PT%20%C2%B7%20ES-0F4C5C">
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.pt-BR.md">Português</a> · Español
</p>

# RoundTable

RoundTable es un conjunto pequeño de archivos markdown que enseña a una IA de programación a trabajar de forma ordenada. Lo copias en tu proyecto y, desde ese momento, el asistente lee un reglamento corto una vez por sesión, pregunta antes de actuar, hace un paso a la vez, comprueba su propio trabajo de forma barata y te dice qué queda pendiente.

Está hecho para dos tipos de personas: desarrolladores con experiencia que quieren un asistente predecible, y desarrolladores junior que quieren aprender buenos hábitos mientras trabajan con IA. Los archivos son texto simple, así que puedes leer cada regla que sigue la IA y cambiar cualquiera de ellas.

Claude Code es la herramienta probada en sesiones reales. Los adaptadores para Codex y Cursor están incluidos, pero no se han probado, y cualquier chat funciona si pegas un archivo.

**En esta página:** [Por qué existe](#por-qué-existe) · [Cómo funciona](#cómo-funciona) · [Instalación rápida](#instalación-rápida) · [Instalar a mano](#instalar-a-mano) · [Una primera sesión](#una-primera-sesión) · [Qué hay dentro](#qué-hay-dentro) · [Aprende las ideas](#aprende-las-ideas) · [unslop](#usarlo-con-unslop) · [Resultados](#resultados-hasta-ahora) · [Preguntas frecuentes](#preguntas-frecuentes) · [Cómo contribuir](#cómo-contribuir) · [Licencia](#créditos-y-licencia)

## Por qué existe

Si la dejas sola, una IA suele adivinar cuando debería preguntar, añade cosas que nadie pidió, repite la misma corrección que ya falló, dice que terminó sin comprobar y pierde el hilo entre una sesión y otra. RoundTable escribe el comportamiento contrario en un lenguaje simple, con cada orden diciendo qué hacer, dónde y hasta dónde.

Hay una segunda razón, que es el costo. La IA vuelve a leer toda la conversación en cada turno, así que lo que ya se leyó se cobra de nuevo cada vez. En sesiones largas eso se acumula sin llamar la atención, como las cuotas de un préstamo. El trabajo ordenado, con menos rodeos y menos relectura, es la parte del costo que RoundTable intenta controlar. Es un intercambio de algo de costo por previsibilidad, sin promesa de ahorro, y la sección de [resultados](#resultados-hasta-ahora) muestra lo que se midió de verdad.

## Cómo funciona

<p align="center">
  <img src="docs/images/flow.es.svg" alt="Una sesión en seis pasos: lee una vez, pregunta antes, planifica, un paso a la vez, verifica de forma barata e informa con Hecho, Pendiente y Depende de ti. Entre sesiones, un resumen de traspaso y memoria guardada solo tras tu sí." width="100%">
</p>

1. **Lee una vez.** El asistente lee `CORE.md`, de unas 40 líneas, una vez por sesión. No lo vuelve a leer, salvo que el contexto se haya borrado y tú lo pidas.
2. **Pregunta antes.** Cuando la petición es ambigua, hace todas sus preguntas en un solo mensaje, con una sugerencia para cada una, para que puedas responder "ok".
3. **Planifica.** Propone pasos cortos, en orden, antes de tocar nada.
4. **Un paso a la vez.** Hace solo lo que se pidió. No añade funciones, dependencias ni abstracciones por su cuenta, y sigue las convenciones que tu proyecto ya tiene.
5. **Verifica de forma barata.** Comprueba el resultado con la prueba más barata que lo demuestre, y dice lo que no pudo comprobar.
6. **Informa.** Toda respuesta que implicó trabajo termina con tres bloques: Hecho, Pendiente y Depende de ti.

Dos cosas llevan el contexto de una sesión a la siguiente. Un resumen de traspaso de unas 15 líneas, que pegas en el próximo chat, y un archivo de memoria pequeño que la IA solo escribe después de que digas que sí.

En decisiones, planificación y diseño nuevo, el asistente también convoca un consejo. Cuatro voces con papeles opuestos discuten entre bastidores, y tú recibes una sola respuesta.

<p align="center">
  <img src="docs/images/council.es.svg" alt="El consejo: un crítico, un creativo, un optimista y un pragmático alimentan una sola respuesta, con la recomendación, el argumento que más pesó y lo que tú decides." width="100%">
</p>

La razón del consejo es que una IA tiende a darle la razón a quien pregunta. El crítico tiene que señalar un caso concreto en el que la idea falla, y la respuesta final solo puede estar de acuerdo contigo si explica por qué.

## Instalación rápida

Necesitas git (o el ZIP descargado de GitHub) y PowerShell o un shell. El instalador copia los archivos en tu proyecto. No usa la red, no borra nada y nunca sobrescribe un archivo si no lo pides.

**macOS y Linux**

```bash
git clone https://github.com/Terra47/RoundTable.git
cd RoundTable
./install.sh --lang es --target ~/codigo/mi-proyecto
```

Si el shell dice "permission denied", ejecuta `bash install.sh --lang es --target ~/codigo/mi-proyecto`.

**Windows (PowerShell)**

```powershell
git clone https://github.com/Terra47/RoundTable.git
cd RoundTable
.\install.ps1 -Lang es -Target C:\codigo\mi-proyecto
```

Si PowerShell bloquea el script, ejecútalo solo esta vez con `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Lang es -Target C:\codigo\mi-proyecto`.

Los dos scripts son cortos, así que léelos antes de ejecutarlos. Después abre tu herramienta de IA en la carpeta del proyecto y trabaja como siempre. Deberías ver al asistente leer `roundtable/CORE.md` antes que nada, y terminar las respuestas con Hecho, Pendiente y Depende de ti. Si no lee el archivo, comprueba que abriste la herramienta en la raíz del proyecto, o usa el mensaje inicial de la próxima sección.

### Opciones

| Opción (PowerShell o shell) | Qué hace |
|---|---|
| `-Lang` o `--lang` | `en`, `pt-br` o `es`. El valor por defecto es `en`. |
| `-Target` o `--target` | La carpeta del proyecto. Por defecto es la carpeta actual. |
| `-Tools` o `--tools` | `claude` (por defecto), `agents`, `cursor` o `all`. En el shell, une varios con comas, por ejemplo `claude,agents`. |
| `-DryRun` o `--dry-run` | Muestra lo que pasaría y no escribe nada. |
| `-Force` o `--force` | Actualiza una carpeta `roundtable/` y una regla de Cursor que ya existan. |

Qué hace:

- Copia el núcleo y los siete módulos en `roundtable/` dentro de tu proyecto.
- Crea `CLAUDE.md` con dos líneas que apuntan al núcleo. Si ya tienes un `CLAUDE.md`, añade esas dos líneas al final y conserva todo lo que escribiste.
- Con `-Tools agents` o `all`, hace lo mismo con `AGENTS.md`. Con `cursor` o `all`, crea la regla de Cursor en `.cursor/rules/`.

Ejecutarlo dos veces no cambia nada y lo avisa. El script de PowerShell se probó en Windows, y el de shell en Git Bash de Windows. Ninguno se ha ejecutado todavía en un macOS o Linux real, así que cuéntame cómo te va. En una sesión real de Claude Code, en una carpeta recién instalada, la IA leyó el núcleo por su cuenta.

## Instalar a mano

Si prefieres no ejecutar un script, copia la carpeta de tu idioma en tu proyecto con el nombre `roundtable/`.

```bash
cp -r RoundTable/es mi-proyecto/roundtable
```

```powershell
Copy-Item -Recurse RoundTable\es mi-proyecto\roundtable
```

Después añade el adaptador de tu herramienta, que es un archivo de dos líneas que le indica a la IA que lea `CORE.md` una vez.

| Herramienta | Adaptador | Dónde ponerlo | Estado |
|---|---|---|---|
| Claude Code | `es/adapters/CLAUDE.md` | `CLAUDE.md` en la raíz del proyecto | Probado en sesiones reales |
| Codex y herramientas que leen `AGENTS.md` | `es/adapters/AGENTS.md` | `AGENTS.md` en la raíz del proyecto | No probado |
| Cursor | `es/adapters/cursor/roundtable.mdc` | `.cursor/rules/roundtable.mdc` | No probado |
| Un chat sin acceso a archivos | Pega `CORE.md` | En el primer mensaje | Manual |

Si ya tienes un `CLAUDE.md` o un `AGENTS.md`, añade las dos líneas a ese archivo en lugar de reemplazarlo. La regla de Cursor no se aplica a todas las conversaciones. Cursor la carga cuando la descripción coincide con la tarea, o cuando escribes `@roundtable`.

Sin ningún adaptador, empieza cada sesión nueva, o cada sesión después de un `clear`, con este mensaje:

> Lee solo una vez el archivo roundtable/CORE.md. Después empecemos la tarea: (describe la tarea).

También probé una skill de Claude Code, pero no apareció en mi prueba, así que no se incluye.

**Para desinstalar**, borra la carpeta `roundtable/`, quita las dos líneas de `CLAUDE.md` o de `AGENTS.md` y borra `.cursor/rules/roundtable.mdc` si lo añadiste.

## Una primera sesión

Este es el final de una prueba real, resumido y traducido. La tarea era "Añade una página de contacto, con un formulario de nombre, correo y mensaje, validación en el navegador que impida el envío vacío y un enlace en el menú de todas las páginas". La IA había leído `CORE.md` antes de empezar, y así cerró.

```
Creé la página de contacto con un formulario y puse el enlace "Contacto" en el
menú de las tres páginas. Solo leí el código, no abrí el navegador.

Hecho
- contact.html: formulario con nombre, correo y mensaje. El menú es igual al de
  las otras páginas y "Contacto" aparece subrayado en la página actual.
- Validación nativa del navegador, sin JavaScript. Los tres campos son
  obligatorios y el correo debe tener un formato válido.
- index.html y about.html: "Contacto" en el menú ahora lleva a contact.html.
- style.css: estilos del formulario con el mismo aspecto, con esquinas rectas
  y sin sombra.

Pendiente (provisional)
- El formulario envía por mailto:contato@casapetrol.example. Ese correo es
  ficticio y el envío solo abre el programa de correo del visitante. No hay
  servidor para recibir el mensaje. Un comentario en el HTML lo marca.
- Los textos de las etiquetas y el título de la página son míos y aún no los
  revisaste.

Depende de ti
- ¿Cuál es el correo real o el servicio que recibirá los mensajes? Eso define
  el destino del formulario.
```

Fíjate en lo que hay ahí. La IA dice lo que no verificó, marca los marcadores de posición como provisionales, no inventa un backend y hace solo la pregunta que bloquea el siguiente paso.

## Qué hay dentro

| Archivo | La IA lo lee | Qué cubre |
|---|---|---|
| `CORE.md` | Una vez por sesión | Las reglas que siempre valen: orden de trabajo, alcance, contexto, memoria, errores repetidos, diseño, opinión y resumen |
| `modules/questions.md` | Cuando la petición es ambigua | Cómo preguntar en un bloque con sugerencias, y cuándo no preguntar |
| `modules/council.md` | En decisiones, planificación y diseño nuevo | Las cuatro voces y la respuesta única |
| `modules/design.md` | Cuando la tarea toca la apariencia | El ancla de diseño, prototipos solo bajo demanda, el registro de lo aprobado |
| `modules/handoff.md` | Al final de una sesión | El resumen de 15 líneas para el próximo chat |
| `modules/memory.md` | Al guardar decisiones | Memoria pequeña, guardada solo tras tu sí |
| `modules/anti-patterns.md` | Antes de escribir o cambiar código | Catorce errores comunes de programar con IA y qué hacer en su lugar |
| `modules/ui-polish.md` | Cuando una pantalla parece generada | Seis preguntas frente a tu ancla de diseño, y cómo ofrecer unslop |

```
RoundTable/
  README.md, README.pt-BR.md, README.es.md
  install.sh, install.ps1        instaladores
  LICENSE, CONTRIBUTING.md
  en/  pt-br/  es/               el mismo contenido en tres idiomas
    CORE.md
    modules/                     siete módulos
    adapters/                    CLAUDE.md, AGENTS.md, cursor/roundtable.mdc
  benchmark/                     protocolo, resultados en bruto y un modelo de costo
  docs/images/                   los diagramas que usa este README
```

## Aprende las ideas

No necesitas esta sección para usar RoundTable, pero explica por qué existe cada regla, y entenderlo te hace mejor para trabajar con cualquier herramienta de IA.

**¿Qué es el contexto?** Un modelo de IA no recuerda tus mensajes anteriores. Cada vez que envías uno, la herramienta le manda al modelo toda la conversación hasta ese punto, más los archivos que leyó y la salida de cada comando. Ese paquete es el contexto. Su tamaño se cuenta en tokens, que son trozos pequeños de texto, más o menos tres cuartos de una palabra cada uno.

**¿Por qué cuesta volver a leer?** Pagas por los tokens que el modelo lee y por los que escribe. Las herramientas reutilizan el contexto leído hace poco mediante una caché, a un precio mucho menor, y eso es lo que hace viables las sesiones largas, pero la lectura en caché es más barata y aun así tiene precio. Un contexto que crece con cada archivo abierto y cada comando ejecutado encarece cada turno siguiente, y cuando se hace demasiado grande la IA empieza a perder el hilo.

**¿Por qué leer una vez?** Después de que se leyó un archivo, ya está en la conversación. Leerlo otra vez añade una segunda copia, y pagas por las dos en todos los turnos siguientes. RoundTable le indica a la IA que lea las reglas una vez.

**¿Por qué preguntar antes?** Una suposición equivocada cuesta una ronda entera de trabajo que se tira a la basura. Un bloque de preguntas con una sugerencia para cada una cuesta un intercambio corto.

**¿Por qué verificar de forma barata?** Cada llamada a una herramienta hace que el modelo lea de nuevo todo el contexto. Levantar un servidor y manejar un navegador para comprobar una página estática añade varios turnos, y en las primeras mediciones eso fue la mayor parte del costo extra. Muchas veces basta con leer el código modificado o ejecutar un comando rápido.

**¿Por qué la memoria es pequeña?** La memoria también es contexto. Todo lo que se guarda se lee en las sesiones futuras, así que debe contener solo lo que cambiaría una decisión. Pedir tu sí antes evita que la IA la llene de ruido.

**¿Por qué un resumen de traspaso?** Un chat nuevo empieza en blanco. Un resumen con el objetivo, el estado, las decisiones y sus motivos, lo pendiente, el siguiente paso y lo que no hay que repetir es la forma más barata de continuar.

**Un orden de lectura para quien está aprendiendo.** Lee este README, luego `es/CORE.md`, luego `questions.md` y `anti-patterns.md` para ver qué suele salir mal. Después lee `council.md` y `design.md`, y luego `handoff.md` y `memory.md`. Termina con [`benchmark/RESULTS.es.md`](benchmark/RESULTS.es.md) y [`benchmark/protocol.es.md`](benchmark/protocol.es.md), que muestran cómo probar una afirmación en lugar de fiarte de ella.

**Un ejercicio.** Elige una tarea pequeña. Ejecútala una vez sin RoundTable y una vez con él, en chats nuevos. Lee las dos conversaciones y cuenta lo que la IA preguntó, lo que comprobó y lo que dejó pendiente. Es el mismo método que se usa en la carpeta `benchmark`, y funciona con tu herramienta y tu código.

**Si tienes experiencia y quieres solo lo esencial**, instálalo, lee `CORE.md` y quédate con lo que te guste. Todos los archivos son tuyos para editar.

## Usarlo con unslop

[unslop](https://github.com/heydamir/unslop) es una skill de Damir Sokolovsky que convierte interfaces con aspecto de generadas por IA en interfaces con diseño de verdad. Corrige una pantalla que ya existe, sin crear una desde cero. Audita la pantalla, define una dirección y corrige espaciado, color, íconos, texto, tipografía, disposición, detalles, visuales y movimiento, en ese orden, manteniendo el producto y su contenido. Usa la licencia CC BY 4.0.

RoundTable se ocupa del proceso y del ancla de diseño. Cuando la tarea es pulir una pantalla, [`es/modules/ui-polish.md`](es/modules/ui-polish.md) indica a la IA que ofrezca unslop, si está instalado, y que te pregunte antes de ejecutarlo. Sin unslop, el módulo recurre a seis preguntas rápidas frente a tu ancla de diseño. El módulo se escribió de forma independiente y no copia el texto de unslop.

Lo probé tres veces en Claude Code. La IA ofreció unslop, esperó una respuesta y, tras el sí, rediseñó la página sin instalar nada. Algunos comportamientos variaron entre ejecuciones, como la neutralidad con que ofreció la elección, así que trátalo como prometedor y todavía no asentado. Los detalles están en [`benchmark/RESULTS.es.md`](benchmark/RESULTS.es.md). Para el tratamiento completo de interfaces con aspecto de IA, usa el propio unslop.

## Resultados hasta ahora

<p align="center">
  <img src="docs/images/cost.es.svg" alt="Gráfico de barras del costo estimado de una tarea pequeña: unos 0,21 dólares sin RoundTable, 0,36 con el primer núcleo y 0,24 con el núcleo que pide la comprobación más barata." width="100%">
</p>

El resumen honesto es que RoundTable cuesta un poco más y hace al asistente más predecible.

- **Costo.** En una tarea pequeña con un modelo potente, la primera versión del núcleo costó cerca de un 73% más que trabajar sin RoundTable, sobre todo porque la IA verificaba en un navegador. Después de que el núcleo pasó a pedir la comprobación más barata, dos ejecuciones costaron cerca de un 12% más, estimado.
- **Tres chats seguidos.** Las dos condiciones mantuvieron las preferencias, dadas una vez en el primer chat. El costo fue parecido. Con RoundTable las tres páginas quedaron coherentes y no se hizo ningún commit sin que se pidiera, mientras que sin él la página de contacto se desvió de estilo y la IA hizo un commit por su cuenta.
- **Memoria.** La IA rara vez propone memoria por sí sola. Cuando se lo pedí, propuso una entrada corta con el motivo y lo que se rechazó, esperó el sí y guardó exactamente eso. Por eso, pídelo al final de una etapa, con algo como "Propón qué registrar en la memoria sobre estas decisiones".
- **unslop.** Probado tres veces, con algunos comportamientos que variaron.

Lo que no está probado: el ahorro, el comportamiento en proyectos grandes, los modelos más débiles y cualquier herramienta distinta de Claude Code. Las pruebas son pequeñas, las respuestas fueron guionizadas y los costos más recientes están estimados a partir del conteo de tokens. Las tablas completas y las reservas están en [`benchmark/RESULTS.es.md`](benchmark/RESULTS.es.md), los datos en bruto están en los archivos CSV de al lado, y `benchmark/protocol.es.md` explica cómo repetir las pruebas con tu herramienta.

## Preguntas frecuentes

**¿Ahorra dinero?** No hay garantía, y en las primeras mediciones costó más. Es un intercambio de algo de costo por previsibilidad. Mídelo en tu propio trabajo con el protocolo de `benchmark/`.

**¿Funciona en una base de código grande?** No lo sé, porque todas las pruebas usaron tareas pequeñas. Es la prueba más útil que todavía falta.

**¿Puedo usar solo una parte?** Sí. Los archivos son texto simple. Quédate con el núcleo y los módulos que te gusten y edita lo que quieras.

**¿Cambia el modelo de IA?** No. Es un conjunto de instrucciones, y la IA todavía puede ignorarlas. En mis pruebas siguió la mayoría, y algunos comportamientos no fueron estables, como proponer la memoria por sí sola.

**¿Y si mi proyecto ya tiene un `CLAUDE.md` o un `AGENTS.md`?** El instalador añade dos líneas al final y conserva tu contenido. A mano, añade las dos líneas tú mismo.

**¿Es seguro el instalador?** No usa la red, no borra nada y no sobrescribe sin `-Force`. Además es lo bastante corto como para leerlo antes de ejecutarlo.

**¿Puedo usarlo comercialmente?** La licencia, CC BY-NC 4.0, no permite el uso comercial ni la venta del material. Si tu caso no está claro, lee el texto completo en `LICENSE`.

**¿Qué idioma debo instalar?** Usa `--lang en`, `pt-br` o `es`. Las tres carpetas tienen el mismo contenido. En mis pruebas la IA respondió en el idioma de mis mensajes, incluso cuando las reglas estaban en otro idioma.

## Cómo contribuir

Las contribuciones más útiles ahora son pruebas en otras herramientas (Codex, Cursor y otras), ejecuciones en proyectos más grandes y traducciones. [`CONTRIBUTING.md`](CONTRIBUTING.md) explica cómo (en inglés), y hay una plantilla de issue para reportes de prueba que pide la herramienta, su versión y lo que pasó, incluso cuando no funcionó.

## Créditos y licencia

Creado por Terra47. El módulo `ui-polish.md` se inspiró en [unslop](https://github.com/heydamir/unslop), de Damir Sokolovsky, con licencia CC BY 4.0, y se escribió de forma independiente.

Contenido abierto bajo [CC BY-NC 4.0](LICENSE). Puedes usarlo, copiarlo y adaptarlo, siempre que des crédito a Terra47 y no lo uses con fines comerciales ni vendas el material o sus derivados. Rige el texto completo del archivo `LICENSE`. Como la licencia restringe el uso comercial, no cumple la definición técnica de código abierto de la OSI, y por eso este README habla de contenido abierto.
