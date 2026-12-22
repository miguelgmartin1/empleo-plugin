# Plugin «Empleo» para Claude

Kit de búsqueda de empleo para el Claude de una persona: un conector con la app **Mi día** (ofertas, CV base, historias y candidaturas) y seis skills para el trabajo que pide conversación.

| Skill | Para qué |
| --- | --- |
| `empleo:historias` | Construir el banco de logros en formato STAR, preguntando |
| `empleo:evaluar-oferta` | Nota de 1 a 5 con cinco criterios y lo que falta |
| `empleo:adaptar-cv` | Versiones del CV por oferta, por familia de puesto, en inglés o en una página |
| `empleo:carta` | Carta, respuestas de formulario y mensajes a contactos |
| `empleo:entrevista` | Investigar la empresa, preguntas probables y ensayo |
| `empleo:repaso` | Qué aprender tras una entrevista o un rechazo y siguiente paso |

`adaptar-cv` y `carta` llevan `scripts/freno.py`, que compara el texto nuevo con el CV base y las historias y lista cifras, fechas y nombres sin respaldo. Es código, así que funciona aunque el modelo no siga las instrucciones.

Nada se envía solo: el plugin prepara y guarda en la app; aplicar y mandar mensajes lo hace la persona.

## Instalar

1. En Claude (web o escritorio): **Personalizar → Plugins → Añadir → Añadir marketplace** y escribe `miguelgmartin1/empleo-plugin`.
2. Añade el plugin **Empleo**.
3. En la pestaña **Conectores** del plugin, añade y conecta **mi-dia** con el correo autorizado en la app.
4. Activa **Ejecución de código y creación de archivos** en Ajustes → Funciones (las skills lo necesitan).
5. Opcional: activa la sincronización automática del marketplace para recibir las mejoras.

En Claude Code basta con una línea: `/plugin install empleo --marketplace miguelgmartin1/empleo-plugin`.

Las skills funcionan después en el chat web, de escritorio y del móvil. Sin el conector, piden que se pegue el CV y la oferta.

> El conector `mi-dia` (Worker `mi-dia-mcp`) aún no está desplegado: hasta entonces, usa las skills pegando el texto.

## Estructura

```
.claude-plugin/marketplace.json     catálogo (un plugin)
plugins/empleo/
  .claude-plugin/plugin.json
  .mcp.json                         conector remoto mi-dia
  skills/<skill>/SKILL.md           una carpeta por skill
tests/                              pruebas del freno y de la estructura
```

## Desarrollo

```
python3 -m pytest -q
claude plugin validate .
```

## Privacidad

No hay datos personales en este repositorio: los datos viven en la app, detrás de su control de acceso.

El job `privacidad` de Actions lo comprueba en cada push y cada pull request con `scripts/guarda_privacidad.py`. Busca, sin tildes ni mayúsculas, los términos del secreto `TERMINOS_PRIVADOS` (uno por línea: nombre y apellidos, correo, empresas y centros) y cualquier frase de 6 palabras seguidas de las líneas largas (texto del CV). Si encuentra algo, falla y dice el fichero y la línea, nunca el término. Si el secreto falta, también falla.

No pongas en el secreto palabras genéricas («Madrid», «farmacia»): bloquearían textos normales.

## Licencia

Todos los derechos reservados (ver [LICENSE](LICENSE)). Se puede instalar para uso personal; copiarlo, redistribuirlo o listarlo en marketplaces de skills necesita permiso del autor.
