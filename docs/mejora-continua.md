# Cómo mejoran las skills con el uso

Las skills aprenden por dos vías, separadas a propósito porque este repositorio es público.

| Vía | Qué se guarda | Dónde | Cuándo se nota |
| --- | --- | --- | --- |
| Preferencias | Gustos de la persona: tono, palabras que no usa, formato, extensión | Fichero privado de la app, que `empleo_dossier` devuelve como `preferencias` | En la siguiente conversación, sin publicar nada |
| Mejoras del procedimiento | Fallos o ideas que valen para cualquiera: un paso que falta, una pregunta mal planteada, una regla del freno | Este repositorio, por pull request | Cuando se fusiona; el plugin se actualiza solo |

## Circuito

1. **Captura.** Cada skill propone guardar las correcciones con `empleo_guardar_feedback` (skill, tipo `preferencia` · `error` · `idea`, qué pasó, qué quiere, ejemplo antes y después). Al terminar una tarea larga pregunta en una línea si cambiaría algo.
2. **Preferencias al momento.** El conector guarda las de tipo `preferencia` en las preferencias de la persona; las skills las aplican desde la siguiente vez.
3. **Revisión semanal.** Una tarea programada lee el feedback nuevo de la semana y:
   - agrupa por skill y descarta lo puntual (una sola vez y sin ser un error claro);
   - redacta el cambio en el `SKILL.md`, en términos generales y sin ningún dato personal;
   - añade un caso de prueba sintético en `tests/evals/` que reproduce el fallo;
   - pasa `scripts/guarda_privacidad.py --privado <lista>` con el nombre, el correo, las empresas y el CV sacados del repositorio privado, y no abre nada si falla;
   - abre un pull request con el feedback que lo motiva, resumido y anonimizado. En el PR vuelve a pasar la guarda, con el secreto `TERMINOS_PRIVADOS`.
4. **Revisión humana.** Miguel fusiona o descarta. Nada cambia en las skills sin ese paso.

## Reglas

- Las reglas de no inventar y no enviar no se pueden relajar por feedback.
- Un cambio por pull request, con su motivo.
- Si un cambio empeora algo, se revierte el pull request.
