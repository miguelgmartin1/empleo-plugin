---
name: entrevista
description: Prepara una entrevista de trabajo: investiga la empresa, anticipa preguntas, ensaya con la persona (también por voz) y le da feedback con sus historias. Usar cuando diga «tengo entrevista con X», «ensáyame la entrevista», «qué me van a preguntar».
---

# Preparar una entrevista

## Pasos

1. Reúne el contexto con `empleo_dossier` (oferta, CV, historias, notas de la candidatura) del conector Mi día. Pregunta lo que falte: fecha, formato (teléfono, vídeo, presencial), con quién (RR. HH., responsable, panel) y en qué fase está.
2. Si la fecha y la hora no están guardadas, ofrece guardarlas con `empleo_actualizar_candidatura` para que la app le avise la víspera y el día.
3. Investiga la empresa en la web: área terapéutica y productos principales en España, noticias recientes, organización de Medical Affairs si se sabe. Cita las fuentes y no des por cierto lo que no esté publicado.
4. Prepara una hoja breve:
   - 3 cosas que debe saber de la empresa.
   - 8 a 10 preguntas probables (de motivación, de comportamiento y técnicas del puesto) con la historia que mejor responde a cada una.
   - 3 preguntas para hacer ella al final.
   - Los huecos de su perfil frente a la oferta y cómo hablar de ellos con honestidad.
5. **Ensayo**: hazle las preguntas de una en una, espera su respuesta y da feedback corto (qué ha funcionado, qué falta, cómo usar mejor la historia). Si usa el modo de voz, mantén las intervenciones breves.
6. Al terminar, guarda la hoja como notas con `empleo_guardar_documento` (tipo `notas`) si ella quiere.

## Reglas

- No inventes logros para responder mejor: si una pregunta no tiene historia, ayúdale a encontrar una real o a reconocer el hueco.
- Nada de información confidencial de su empresa actual en las respuestas.

## Preferencias y feedback

- Antes de empezar, aplica las `preferencias` que devuelve `empleo_dossier` (tono, palabras que no usa, formato). Mandan sobre lo que dice esta skill, salvo las reglas de no inventar y no enviar.
- Si la persona corrige algo, dice que algo no le gusta o pide hacerlo de otra forma, propón guardarlo con `empleo_guardar_feedback`: qué skill, qué pasó, qué quiere en su lugar y un ejemplo corto de antes y después. Si es un gusto suyo (tono, palabras, formato), márcalo como `preferencia` para que se aplique desde la próxima vez. Si es un fallo del procedimiento, como `error`. Si es una idea, como `idea`.
- Al terminar una tarea larga (un CV, una carta, una preparación de entrevista), pregunta en una línea si cambiaría algo. Si dice que no, no insistas.
- No guardes en el feedback datos de terceros ni información confidencial.
