# IA sin instrucciones

**Dentro de la Caja Negra · 01**　/　Yasmina Sosa

Una guagua sale de Triana a las nueve y media. Hay un pequeño problema. Nadie ha dicho a qué hora sale.

[Empezar el cuaderno](Cuaderno.md#es) · [English workbook](Cuaderno.md#en) · [Laboratorio de agentes →](https://github.com/yassmyss/ai-agents-lab)

## El primer experimento

Copia esta ficha ficticia en el asistente que prefieras. También puedes hacer el ejercicio en papel con la respuesta de la primera práctica.

> El taller empieza a las diez. Habrá una guagua desde Triana.

1. Pide «Redacta el aviso de transporte para quienes asisten al taller».
2. Abre otra conversación con la misma ficha. Pide «Separa la hora del taller de la de salida. Copia la frase que justifica cada hora. Escribe pendiente si falta el dato».
3. Tapa los nombres de las herramientas. Puntúa cada respuesta con un punto por conservar Triana, otro por asignar las diez al taller y otro por dejar abierta la salida.

Si las dos sacan tres puntos, estupendo. Repite con «La guagua llega a las 9.45». Llegar y salir son dos verbos distintos, incluso cuando llevas prisa.

## Para impartirlo en una hora

Dedica 10 minutos a la prueba anterior, 15 a comparar encargos en parejas y 15 a verificar cifras con la práctica 09. Reserva 15 para el aviso de Salitre y 5 para discutir qué dato obligaría a detener la publicación. Recoge dos versiones del aviso y el cálculo. La rúbrica está en la práctica 13.

El material se puede leer sin cuenta ni conocimientos de programación. Probar un chat externo es opcional. Para la práctica 11 necesitas Ollama con un modelo local si quieres ejecutar la prueba. Trabaja con datos ficticios.

## Lecturas

- [Google · Modelos de lenguaje y tokens](https://developers.google.com/machine-learning/crash-course/llm)
- [Ollama · Referencia de consola](https://docs.ollama.com/cli)

## Lector interactivo

[Descargar el proyecto ZIP](https://github.com/yassmyss/ai-from-zero/archive/refs/heads/main.zip), extraer y abrir **index.html** en el navegador. El botón EN cambia el idioma. El lector funciona sin servidor, sin analítica y sin llamadas a modelos. Guarda progreso, tema, idioma y marcadores en el navegador si este lo permite. Las respuestas escritas son temporales. Copia las que quieras conservar antes de cambiar de práctica o idioma.

## Índice · Contents

| Nº | Español | English |
|---|---|---|
| 01 | La guagua que nunca salió | The bus that never left |
| 02 | La siguiente pieza | The next piece |
| 03 | Una tarea, tres motores | One job, three engines |
| 04 | La cata a ciegas | Blind tasting |
| 05 | El encargo que admite un «no sé» | Make room for “unknown” |
| 06 | La cita tiene coartada | An alibi for a citation |
| 07 | El cartel de seis dedos | The six-finger poster |
| 08 | El acta que ascendió a Marta | The minutes promoted Marta |
| 09 | La media tramposa | The slippery average |
| 10 | El correo que salió dos veces | The email that went out twice |
| 11 | El modelo se queda en casa | A model at home |
| 12 | ¿Hace falta el apellido? | Do we need a surname? |
| 13 | Proyecto · La última plaza | Project · The last seat |

## English quick start

Open the [workbook](Cuaderno.md#en) or download the ZIP above, extract it, open index.html and select EN. The reader runs offline. Progress is local to your browser. Written drafts clear when switching lessons or languages. Each exercise includes a worked answer. Try the final project before opening its solution.

## Edición y mantenimiento

Edita [course.txt](course.txt) en pares de líneas, primero español y luego inglés. Separa con una barra vertical los siete campos de cada línea en este orden.

1. Título
2. Explicación
3. Ejercicio
4. Solución
5. Pregunta de control
6. Opción correcta
7. Distractor

Modifica [reader.html](reader.html) para cambiar la interfaz. Ejecuta `python build.py` desde la carpeta del proyecto para regenerar index.html y Cuaderno.md. Comprueba los dos idiomas antes de subir cambios.

**0.1.0 · 29 de diciembre de 2026** — Primera edición bilingüe. Casos y cifras de Salitre ficticios. Autoría editorial del proyecto · Yasmina Sosa. Sin licencia abierta asignada en esta edición.
