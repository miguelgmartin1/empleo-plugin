---
name: historias
description: Construye o mejora el banco de logros profesionales en formato STAR (situación, tarea, acción, resultado) a partir del CV base, preguntando a la persona. Usar en la primera sesión de búsqueda de empleo, cuando pida «montemos mis historias», «mis logros», o cuando otra tarea necesite ejemplos que aún no existen.
---

# Banco de historias STAR

Las historias son la materia prima de las cartas, las respuestas de los formularios y las entrevistas. Solo valen si son ciertas y concretas, así que se construyen preguntando, nunca suponiendo.

## Pasos

1. Lee el CV base y las historias que ya existan con `empleo_historias` del conector Mi día. Si el conector no está disponible, pide a la persona que pegue su CV.
2. Propón una lista de 8 a 12 logros candidatos sacados del CV (uno o dos por puesto), y pregunta cuáles quiere trabajar primero.
3. Para cada logro, pregunta de uno en uno, en frases cortas:
   - **Situación**: qué pasaba y en qué contexto.
   - **Tarea**: qué le tocaba a ella.
   - **Acción**: qué hizo exactamente (en primera persona, verbos concretos).
   - **Resultado**: qué cambió. Pide una cifra solo si la sabe; si no, un resultado cualitativo honesto.
4. Redacta la historia en 4 a 6 líneas, con las competencias que demuestra (por ejemplo: comunicación científica, formación, gestión de proyectos, relación con profesionales sanitarios, trabajo con datos).
5. Enséñasela y pregunta si es exacta. Corrige lo que diga.
6. Solo con su visto bueno, guárdala con `empleo_guardar_historia`.

## Reglas

- Ninguna cifra, nombre o fecha que ella no haya dicho o que no esté en el CV.
- Si una historia no tiene resultado medible, se dice así; no se redondea.
- Nada de datos de pacientes ni información confidencial de su empresa: se describe el tipo de trabajo, no los datos internos.
