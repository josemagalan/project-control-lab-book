# Control integrado de proyectos a la vista

*Valor ganado, programación ganada y duración ganada en un laboratorio interactivo*

> **Borrador en revisión.** Versión 0.9, sin DOI. La 1.0 llegará tras la revisión de los autores.

Libro para aprender a controlar un proyecto en marcha: cómo va, cuánto costará, cuándo terminará y qué se puede hacer. Las actividades se hacen con el portal [Control integrado de proyectos](https://josemagalan.github.io/project-control-lab/) ([repositorio](https://github.com/josemagalan/project-control-lab)). Está pensado para el grado, y sus secciones avanzadas sirven también para el máster. Continúa donde termina [*Proyectos a la vista*](https://josemagalan.github.io/project-network-lab-book/), pero puede leerse por separado.

**In English.** An open textbook, in Spanish, on integrated project control: earned value, earned schedule and earned duration, from primary data to interpretation, forecasting and decisions, with activities on an interactive portal. An English edition is in preparation.

## Contenido

Una primera parte de once capítulos: diagnóstico inicial, línea base, medición del avance, valor ganado, programación y duración ganadas, previsiones, localización de problemas, decisiones, un caso completo, situaciones para interpretar y control con incertidumbre. La segunda parte, «El portal en clase», es para el profesorado: recorrido por el portal, ejercicios, examen y Moodle, y cómo preparar una asignatura. Los apéndices reúnen fórmulas, un glosario español–inglés y un índice de actividades. Los proyectos y los datos de los ejemplos son inventados.

## Cómo se genera

Hacen falta [Quarto](https://quarto.org) (1.10 o posterior), Python 3 y, para las comprobaciones, Node 22.

```bash
quarto render                   # salida en _book/
node comprobaciones/html.cjs    # enlaces, anclas y textos alternativos
```

- Cada capítulo es un archivo `.qmd`. `filtros/indices.py` numera ejemplos y ejercicios y genera `indice.qmd` y `actividades.qmd`; no se editan a mano.
- Las figuras propias están en `figuras/`, junto al guion que genera cada una. `figuras/datos.cjs` toma los datos de una copia local del portal.
- `pdf/generar.py` produce la edición en PDF, con las soluciones al final de cada capítulo y un código QR por enlace al portal ([instrucciones](pdf/LEEME.md)).
- Al subir cambios a `main`, GitHub Actions genera el libro, lo comprueba y lo publica en GitHub Pages.

## Autores

José Manuel Galán (autor de correspondencia), Silvia Díaz-de la Fuente, Virginia Ahedo, María Pereda y José Ignacio Santos. Las filiaciones y los ORCID están en `_quarto.yml`.

## Uso de IA

En la preparación de este material se han usado asistentes de IA.

## Agradecimientos

Este trabajo ha contado con el apoyo parcial del acceso a modelos de OpenAI y de Claude, concedido a través del programa ChatGPT for Academic Researchers y del plan Claude Team para científicos de Anthropic, respectivamente.

## Licencia

- Texto, figuras propias y ejercicios: [CC BY 4.0](LICENSE-CONTENT.md).
- Código: [MIT](LICENSE).
- KaTeX y el estilo APA de CSL conservan sus licencias (`vendor/`). La tipografía del PDF, Noto Sans, tiene licencia SIL OFL 1.1 (`pdf/fuentes/`).
