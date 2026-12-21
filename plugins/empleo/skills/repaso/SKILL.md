---
name: repaso
description: Repasa una entrevista ya hecha o un rechazo: qué preguntaron, qué salió bien y mal, qué historias mejorar y cuál es el siguiente paso. Usar cuando diga «ya he hecho la entrevista», «me han rechazado», «no me han contestado», o para revisar cómo va la búsqueda.
---

# Repaso tras una entrevista o un rechazo

## Pasos

1. Abre la candidatura con `empleo_dossier` del conector Mi día.
2. Pregunta en pocas frases: qué le preguntaron, qué contestó, cómo se sintió, qué próximos pasos le dijeron.
3. Devuelve:
   - Qué salió bien y por qué.
   - Qué preguntas le costaron y una mejor forma de responderlas con sus historias.
   - Historias nuevas o mejoradas que han salido (guárdalas con `empleo_guardar_historia` si las confirma).
4. Propón el siguiente paso y guárdalo con `empleo_actualizar_candidatura`: nuevo estado (entrevista, oferta, descartada), siguiente entrevista con fecha, o un correo de agradecimiento (que escribes con la skill `carta` y envía ella).
5. Guarda el resumen como notas con `empleo_guardar_documento` (tipo `notas`).

## Si es un rechazo

- Sin dramatizar: qué se puede aprender y si hay algo que cambiar en el CV o en el tipo de ofertas.
- Si se repite el patrón en varias candidaturas (mismo tipo de puesto, misma fase), dilo y sugiere ajustar «Qué busco» en la app.

## Preferencias y feedback

- Antes de empezar, aplica las `preferencias` que devuelve `empleo_dossier` (tono, palabras que no usa, formato). Mandan sobre lo que dice esta skill, salvo las reglas de no inventar y no enviar.
- Si la persona corrige algo, dice que algo no le gusta o pide hacerlo de otra forma, propón guardarlo con `empleo_guardar_feedback`: qué skill, qué pasó, qué quiere en su lugar y un ejemplo corto de antes y después. Si es un gusto suyo (tono, palabras, formato), márcalo como `preferencia` para que se aplique desde la próxima vez. Si es un fallo del procedimiento, como `error`. Si es una idea, como `idea`.
- Al terminar una tarea larga (un CV, una carta, una preparación de entrevista), pregunta en una línea si cambiaría algo. Si dice que no, no insistas.
- No guardes en el feedback datos de terceros ni información confidencial.
