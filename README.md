# BCN Fresca · Isla de calor urbana en Barcelona

¿Dónde sería más útil instalar un punto de sombra en Barcelona y cómo sabríamos si funciona? **BCN Fresca** es un trabajo de Gestión de Proyectos que desarrolla esa pregunta desde el diagnóstico hasta el diseño de un piloto y dos prototipos digitales.

[Memoria del proyecto](./entrega/BCN_Fresca_Memoria.pdf) · [Presentación](./entrega/BCN_Fresca_Presentacion.pdf) · [Guía del prototipo](./5_prototipo/LEEME.md)

## El proyecto en contexto

El asfalto y la falta de vegetación favorecen la acumulación de calor, pero un mapa de temperaturas no basta para decidir dónde intervenir: también importa quién utiliza el espacio, si hay sombra en las horas de más calor y qué refugios climáticos quedan cerca.

La propuesta combina **dos módulos de sombra desmontables**, cuatro bancos accesibles y seis jardineras con señalización hacia los refugios oficiales. Para evaluar el efecto local, el equipo plantea comparar las lecturas de dos sensores en la intervención con las de otros dos en puntos de control. Ciutat Meridiana es la primera candidata; el Raval y el Besòs i el Maresme sirven de contraste. **El emplazamiento no es definitivo y el piloto no se ha instalado.**

## Materiales del repositorio y proceso de trabajo

| Etapa | Qué hicimos y dónde consultarlo |
|---|---|
| 1. Del problema a la idea | Identificamos las causas del calor urbano y los grupos más expuestos. [Comparamos tres alternativas](./1_reto_idea/alternativas.md): plantar árboles, crear solo una aplicación o combinar sombra modular e información. Elegimos la tercera por su equilibrio entre efecto inmediato, equidad, rapidez y circularidad. |
| 2. De la idea al plan | Delimitamos el alcance, dividimos la intervención en tareas y asignamos responsables. El [plan de gestión](./2_plan_gestion/plan_gestion.md) reúne la planificación; el análisis PERT y el diagrama de Gantt permiten ver qué actividades dependen de otras. |
| 3. Costes, riesgos e impacto | Estimamos cuánto costaría el piloto y qué podría impedir su ejecución. El [resumen de costes y riesgos](./3_costes_riesgos_impacto/resumen_costes_riesgos.md) recoge los supuestos; la [teoría del cambio](./3_costes_riesgos_impacto/teoria_del_cambio.md) relaciona la intervención con lo que se mediría: sombra útil, temperatura y uso del espacio. |
| 4. Participación y decisiones | Identificamos a los actores implicados y definimos a quién consultar, quién tomaría las decisiones y cómo comunicar los avances. El [modelo de gobernanza](./4_stakeholders_gobernanza/gobernanza.md) documenta esa distribución. |
| 5. Prototipo y entrega | Tradujimos la propuesta en un panel para comparar decisiones y una web para la ciudadanía. Documentamos las [pruebas del prototipo](./5_prototipo/PRUEBAS_V3.md) y reunimos la memoria, las diapositivas y el guion de defensa en la [entrega final](./entrega/). |

## Cómo empezar

1. Descarga el repositorio y abre el [panel de decisión](./5_prototipo/dashboard/dashboard.html) en un navegador. Cambia del escenario base al alto para comparar costes; después, aumenta el peso de la equidad y observa cómo cambia la puntuación de los barrios candidatos.
2. Explora el mapa de los 73 barrios. Al abrirlo muestra **datos ficticios**, no temperaturas en directo. El [anexo del mapa térmico](./5_prototipo/dashboard/ANEXO_MAPA_TERMICO.md) explica cómo consultar temperaturas históricas de superficie o importar datos verificables.
3. Abre la [web ciudadana](./5_prototipo/webapp/index.html), consulta el enlace a la red oficial de refugios y prueba a registrar una valoración. El comentario se guarda en el navegador: no se envía al Ayuntamiento.

## Equipo y seguimiento

Biel coordinó la planificación; Arnau se centró en la investigación y las fuentes; Clàudia, en el análisis urbano y las zonas vulnerables; y Elsa, en el diseño de la solución y el prototipo. El [diagrama de Gantt](./GANTT.md) muestra la secuencia del trabajo y el [tablero Kanban](./KANBAN.md) permite consultar el estado de las tareas.
