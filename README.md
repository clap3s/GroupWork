# BCN Fresca · Isla de calor urbana en Barcelona

¿Dónde sería más útil instalar un punto de sombra en Barcelona y cómo sabríamos si funciona? **BCN Fresca** es un trabajo de Gestión de Proyectos que desarrolla esa pregunta desde el diagnóstico hasta el diseño de un piloto y dos prototipos digitales.

[Memoria del proyecto](./entrega/BCN_Fresca_Memoria_Revisada.pdf) · [Presentación](./entrega/BCN_Fresca_Presentacio_Revisada.pdf) · [Guion de defensa](./entrega/BCN_Fresca_Guio_Defensa_10min_Revisat.pdf) · [Guía del prototipo](./5_prototipo/LEEME.md)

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

El [diagrama de Gantt](./GANTT.md) distingue dos calendarios:

- **Trabajo académico (A1–A10).** La planificación abarca del 9 de noviembre al 17 de diciembre de 2026. Arnau se encarga de la revisión bibliográfica y comparte el diagnóstico con Clàudia, que compara zonas y alternativas con Elsa. Biel prepara el plan de gestión y comparte el análisis de costes y riesgos con Arnau, y el de gobernanza con Clàudia. Elsa y Arnau se encargan del prototipo y las pruebas. Las tres últimas tareas son conjuntas: revisión del 14 al 15 de diciembre, ensayo el 16 y entrega y presentación previstas para el **17 de diciembre**.
- **Piloto municipal hipotético (T1–T10).** El segundo calendario estima **27 semanas** a partir del 1 de marzo de 2027. La ruta crítica pasa por la selección del emplazamiento, los permisos y la financiación, las compras, la instalación, la activación, el seguimiento en verano y la evaluación final. Son plazos de una posible intervención, no actuaciones municipales confirmadas.

Para saber **qué estaba previsto**, consulta el [calendario académico por tarea](./2_plan_gestion/gantt_academico.csv). Para saber **qué ha validado el equipo**, consulta el [tablero Kanban](./KANBAN.md). En la versión actual, las diez tareas académicas figuran en «Pendiente de validación / cierre»: que exista un documento o haya llegado su fecha prevista no significa que el equipo lo haya aprobado.
