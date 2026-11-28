# RoundTable

[English](README.md) · [Português](README.pt-BR.md)

Un conjunto de archivos markdown para guiar a una IA durante el desarrollo de software. La idea es que lea el contexto una sola vez, pregunte antes de actuar, guarde solo lo que importa y diga siempre qué queda pendiente.

Esta traducción al español ya fue revisada. Las mejoras siguen siendo bienvenidas (consulta `CONTRIBUTING.md`).

La v1 ya salió. Mis primeras mediciones muestran que, en una tarea pequeña, cuesta más, aunque un cambio posterior en el núcleo redujo ese costo en dos ejecuciones, así que consulta Costo medido más abajo. La carpeta `benchmark/` contiene el protocolo y los resultados.

## Origen
Cada vez que la IA relee el contexto, ese tramo vuelve a cobrarse en tokens. En sesiones largas la cuenta crece sin llamar la atención, como las cuotas de un préstamo. Lo que me ayudó fue escribir instrucciones en orden, con cada orden diciendo qué hacer, dónde y hasta dónde.

Una IA sigue bien lo que está escrito con claridad, y RoundTable reúne ese texto.

## Uso
### Instalación rápida
Descarga o clona este repositorio y ejecuta el instalador en tu proyecto. Con las opciones por defecto copia el núcleo y los módulos a `roundtable/` y crea `CLAUDE.md`, o añade dos líneas al tuyo si ya existe. Después solo abre Claude Code en el proyecto y trabaja como siempre, porque la IA lee el núcleo por su cuenta.

Windows (PowerShell):
```powershell
.\install.ps1 -Lang es -Target C:\ruta\de\tu\proyecto
```

macOS y Linux:
```bash
./install.sh --lang es --target ~/ruta/de/tu/proyecto
```

Añade `-Tools all` (o `--tools all`) para crear también el `AGENTS.md` de Codex y la regla de Cursor. Añade `-DryRun` (o `--dry-run`) para ver qué pasaría sin escribir nada. No se sobrescribe nada sin `-Force` (o `--force`), y los scripts no usan la red ni borran archivos. Son cortos, así que léelos antes de ejecutarlos. El script de PowerShell se probó en Windows, y el de shell se probó en Git Bash de Windows, pero no en un macOS o Linux real. En una sesión real de Claude Code en una carpeta recién instalada, la IA leyó el núcleo por su cuenta.

### A mano
Copia la carpeta de tu idioma (`es/`) en la raíz de tu proyecto y renómbrala `roundtable/`. En cada sesión nueva, o después de un `clear`, envía este mensaje.

> Lee solo una vez el archivo roundtable/CORE.md. Después empecemos la tarea: (describe la tarea).

La IA abre los archivos de `roundtable/modules/` solo cuando los necesita, y también una sola vez. Evita dejar el archivo referenciado en cada mensaje, porque eso trae de vuelta el costo que quieres evitar.

### Para no escribir el mensaje cada vez
La carpeta `adapters/` tiene un archivo listo para cada herramienta, y todos hacen lo mismo, que es indicarle a la IA que lea `CORE.md` una vez.

- `AGENTS.md` va en la raíz del proyecto y sirve para Codex y otras herramientas que lo leen. Como se carga en cada sesión, tiene solo dos líneas.
- `CLAUDE.md` va en la raíz del proyecto y sirve para Claude Code, que lo carga en cada sesión. Si ya tienes un `CLAUDE.md`, añade estas dos líneas.
- `cursor/roundtable.mdc` va en `.cursor/rules/roundtable.mdc`. No se aplica a todas las conversaciones, y Cursor lo carga cuando la descripción coincide con la tarea o cuando escribes `@roundtable`.

Solo el archivo de Claude Code se probó en una sesión real, y en esa prueba la IA leyó `CORE.md` por su cuenta y siguió las reglas. Los archivos de `AGENTS.md` y de Cursor siguen la misma idea, pero no se han probado. También probé una skill de Claude Code, pero no apareció en mi prueba, así que no se incluye.

Sobre la memoria, en mis pruebas la IA rara vez propuso guardar algo por su cuenta. Cuando le pedí que propusiera qué registrar, lo hizo, en el formato corto del módulo de memoria con el motivo y lo que se rechazó, esperó el sí y luego guardó exactamente lo que aprobé. Por eso, pídelo al final de una etapa, con algo como "Propón qué registrar en la memoria sobre estas decisiones". Esto se probó una vez.

## Dos caminos
Quien ya desarrolla y quiere solo lo necesario puede leer `CORE.md` y elegir los módulos que le sirvan. La IA tiende a responder de forma más técnica y directa.

Quien está aprendiendo y quiere crear buenos hábitos puede leerlo todo, en el orden de la lista de abajo, y la IA empieza a explicar el motivo de cada paso.

## Archivos
```
README.md               visión general y uso (inglés)
README.pt-BR.md         lo mismo en portugués
README.es.md            lo mismo en español
CONTRIBUTING.md         cómo añadir una traducción
install.ps1, install.sh instaladores para Windows, macOS y Linux
LICENSE                 CC BY-NC 4.0
es/
  CORE.md               reglas que valen en cada sesión
  adapters/             archivos listos para Codex, Claude Code y Cursor
  modules/
    questions.md        cómo preguntar y ordenar tareas
    council.md          cuatro voces opuestas y una sola respuesta
    design.md           ancla de diseño, prototipos a demanda
    handoff.md          resumen para la próxima sesión
    memory.md           memoria pequeña, guardada con aprobación
    anti-patterns.md    errores comunes de vibecoding
    ui-polish.md        pulido visual e integración con unslop
en/                     el mismo contenido en inglés
pt-br/                  el mismo contenido en portugués
benchmark/              protocolo de medición, resultados y un modelo de costo
```

## Principios
La idea es ganar eficiencia con el orden del trabajo, sin pedirle a la IA que sea breve. El usuario decide, y la IA sugiere, pregunta y ejecuta. La IA puede estar de acuerdo cuando explica el motivo. La memoria solo se guarda con aprobación, y lo pendiente se mantiene a la vista.

## Costo medido
Hice una primera prueba en Claude Code con Sonnet 5.5 en una tarea pequeña, añadir una página de contacto a un sitio de dos páginas, con dos ejecuciones sin RoundTable y tres con él. Las ejecuciones sin él costaron US$ 0,19 y 0,23. Las ejecuciones con él costaron US$ 0,34, 0,36 y 0,39, es decir, cerca de un 73% más en promedio.

Casi todo el costo extra vino del número de turnos, ya que leer los archivos pesa poco. Con RoundTable la IA probó la página en un servidor local y en un navegador, y cada llamada a una herramienta hace que se lea de nuevo todo el contexto. A cambio, entregó un resultado probado y dijo qué no había comprobado, mientras que las ejecuciones sin él no probaron nada. Todavía no sé si esa verificación evita defectos que compensen el costo, porque en ninguna de las cinco ejecuciones se detectó un error del producto.

Cinco ejecuciones en una tarea pequeña con un modelo potente son solo un punto de partida. Por eso veo RoundTable como un intercambio de costo por previsibilidad, sin garantía de ahorro. En tareas pequeñas con un modelo potente puede que no compense, y su efecto en proyectos largos con varias sesiones solo tuvo una primera prueba pequeña, descrita más abajo. Los números en bruto están en `benchmark/results.csv`. Desde esta prueba, el núcleo pide la comprobación más barata que demuestre el resultado y que no se hagan preguntas cuando nada bloquea el siguiente paso. Medí dos ejecuciones de esa versión, descritas más abajo.

Con el núcleo modificado ejecuté dos sesiones más. Costaron unos US$ 0,25 y 0,22 estimados, cerca de las ejecuciones sin RoundTable (0,19 y 0,23). La IA leyó el núcleo y un módulo, verificó solo la sintaxis del script y dijo que no había abierto la página. Estas dos ejecuciones tienen reservas. Se iniciaron con la herramienta de sesiones de la aplicación, que añade texto al primer mensaje, una de ellas hizo un commit por su cuenta, y el costo se estima a partir de los tokens y no se leyó de `/usage`. Dos ejecuciones siguen siendo una muestra pequeña. Después añadí al núcleo una línea que prohíbe commits, pushes y publicaciones sin que el usuario lo pida, y esa versión no se ha medido.

También hice una prueba de varias sesiones. Las mismas tres tareas (una página de inicio, una página Sobre y una página de contacto) se hicieron en tres chats nuevos, con las preferencias dadas solo en el primero: sin sombras, sin degradados y botones rectos. Hice una ejecución sin RoundTable y una con él, pegando un resumen de traspaso entre los chats. Ninguna perdió las preferencias, con 0 infracciones en el CSS según un script, y el costo fue casi el mismo, unos US$ 0,73 y 0,76 (estimados, y el segundo incluye dos resúmenes de traspaso). Sin RoundTable, la IA podía leer el CSS que ella misma había escrito, y eso llevaba las preferencias. Con RoundTable, las tres páginas quedaron coherentes entre sí, mientras que sin él la página de contacto salió con un encabezado y un fondo distintos, y la IA hizo un commit por su cuenta en el último chat. La memoria nunca se ejercitó, porque la IA no propuso guardar nada, así que solo se probó el resumen de traspaso. Los resultados están en `benchmark/results-multisession.csv`. Una ejecución por condición, iniciada con la herramienta de sesiones de la aplicación y con respuestas guionizadas, no basta para concluir nada.

`benchmark/cost_model.py` es un modelo aproximado de una sesión con caché. Una versión anterior preveía que RoundTable añadiría entre un 3% y un 9%, y subestimó el efecto porque suponía un prefijo de contexto de 15.000 tokens, cuando el mío real rondaba los 86.000. Ahora usa un prefijo mayor y todavía no incluye los turnos extra de la verificación, así que úsalo para tus propios números hipotéticos.

## Integración con unslop
[unslop](https://github.com/heydamir/unslop) es una skill de Damir Sokolovsky que convierte interfaces con aspecto de generadas por IA en interfaces con diseño de verdad. Usa la licencia CC BY 4.0 y fue la inspiración de [`es/modules/ui-polish.md`](es/modules/ui-polish.md), que escribí de forma independiente y que no copia su texto.

Los dos se complementan. RoundTable se ocupa del proceso y del ancla de diseño, y cuando la tarea es pulir una pantalla, el módulo indica a la IA que ofrezca unslop, si está instalado, y que te pregunte antes de ejecutarlo. Esa es toda la integración. La probé tres veces en Claude Code, con unslop copiado al proyecto como skill. En la primera prueba, la IA leyó el módulo, auditó una página de prueba construida con los vicios habituales de interfaz generada por IA, ofreció unslop y esperó una respuesta, y tras el sí ejecutó unslop y rediseñó la página sin instalar nada ni usar servicios de imagen. No ofreció registrar en la memoria las nuevas decisiones de diseño, que es lo que pide el módulo. La primera fue una sola ejecución, iniciada con la herramienta de sesiones de la aplicación, con respuestas guionizadas en lugar de un usuario real. Después ajusté el módulo y repetí la prueba dos veces, una con unslop y otra con la lista de comprobación rápida. Las dos mejoraron la página y ninguna instaló nada. La IA ofreció la elección de forma neutral en una ejecución y empujó hacia unslop en la otra, y ofreció registrar las decisiones en la memoria solo a medias en una ejecución y nada en la otra, así que esos dos comportamientos todavía no son estables. El camino de unslop costó unos US$ 0,56 (estimados) y dio una página más rica, y el de la lista rápida costó US$ 0,38 y dio una página sobria. Los números están en `benchmark/results-unslop.csv`, y nada de esto garantiza que los problemas visuales desaparezcan. Para el tratamiento completo de interfaces con aspecto de IA, usa el propio unslop.

## Hoja de ruta
- [x] Etapa 0, descubrimiento
- [x] Etapa 1, v0 con el núcleo y los módulos básicos
- [x] Etapa 2, v1 con diseño, traspaso, adaptadores por herramienta, protocolo de medición e inglés
- [x] Etapa 3, primeros resultados de medición y ajustes
- [x] Etapa 4, español (revisado)
- [x] Etapa 5, integración con unslop (probada tres veces, con respuestas guionizadas)
- [x] Prueba de varias sesiones (solo el traspaso, una ejecución por condición)
- [ ] Más idiomas, mediante contribuciones

## Licencia
Contenido abierto bajo [CC BY-NC 4.0](LICENSE). Puedes usarlo, copiarlo y adaptarlo, siempre que des crédito a Terra47 y no lo uses con fines comerciales ni vendas el material o sus derivados. Rige el texto completo del archivo LICENSE.

Como la licencia restringe el uso comercial, no cumple la definición técnica de código abierto de la OSI, y por eso este README habla de contenido abierto.
