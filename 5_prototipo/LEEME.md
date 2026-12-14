# Prototipo y demostración

Dashboard de decisión + webapp informativa

## Dashboard
HTML autónomo en modo demostración: escenarios bajo/base/alto, coste anual y VAN, metas de sombra, temperatura y usos; comparador de candidatos con puntuaciones deliberativas modificables y ponderaciones transparentes. La sección de fuentes enlaza el Atlas, IVAC y datos de refugios. La priorización deliberativa es independiente del nuevo mapa coroplético de los 73 barrios. El mapa muestra datos ficticios al iniciar; permite intentar calcular temperaturas históricas Landsat con conexión, o importar un CSV de origen verificable. No es una medición en directo. Ver [anexo LST](dashboard/ANEXO_MAPA_TERMICO.md).

## Webapp
Página ciudadana del piloto con medidas, recomendaciones informativas, enlace a refugios oficiales y simulación de feedback anónimo local. No hay cuentas, backend, geolocalización ni envío a la administración. El botón exporta comentarios locales a JSON; se puede borrar el registro. No introducir datos personales.

## Guion de demo
1. Abrir dashboard.html, seleccionar un barrio en el mapa y consultar la LST; distinguir la simulación de los datos observados. Cambiar escenario base a alto y comprobar coste. 2. Variar peso de equidad y ver puntuaciones recalculadas. 3. Abrir webapp, consultar red oficial, registrar una valoración de prueba y borrar datos. 4. Explicar que las cifras proyectadas no son observaciones.

## Requisitos antes de desplegar
Cargar datos oficiales con fecha/licencia, geocodificar y validar accesibilidad, integrar fuentes de horarios, verificar accesibilidad WCAG, seguridad y privacidad, realizar prueba de campo y designar propietario del servicio. No usar la maqueta como herramienta de emergencia.

## Entrega y uso de IA
Se ha generado la propuesta, cálculos, tablas, documentos y código con ChatGPT. El equipo debe revisar y aportar criterio propio: justificar emplazamiento, contrastar precios, comprobar demo, actualizar estados y explicar decisiones en defensa. No se afirma que se hayan realizado encuestas, mediciones, permisos ni reuniones reales.


## Actualización final · navegación integrada
Inicio, Dashboard, Mapa térmico y Webapp Barcelona se integran en cada HTML: navegación mediante pestañas internas, sin depender de rutas a otros archivos. Abrir `index.html` del ZIP o el HTML autónomo descargado en Chrome, Edge o Firefox (no en una vista previa de archivos que bloquee JavaScript). Los documentos PDF y PPTX están incorporados como descargas desde Inicio. Se han probado en Chromium mediante carga local del contenido: navegación y retorno, 73 polígonos, selección, zoom, escenarios, formulario, exportación JSON y descarga PDF. La política del entorno impide abrir directamente una URL file://; tampoco se ha verificado una descarga real Landsat. Los datos iniciales siguen siendo ficticios. La memoria y las 12 diapositivas se han actualizado.

## Versión 3 · 12/12/2026
- Laboratorio satelital: selección Landsat 8, Landsat 9 o ambas misiones; búsqueda de escenas ±15 días, selección de escena y consulta de temperatura histórica. Se utilizan archivos públicos, no conexión directa a satélites. ECOSTRESS se enlaza como fuente complementaria, no integrada.
- Tres escenarios ficticios offline: verano cálido (base), día templado (base −8 °C) y episodio extremo (base +6 °C). No son observaciones ni predicciones. La elección provisional del piloto no se basa en estas cifras.
- Pruebas Chromium mediante carga del contenido: 73 polígonos, selección, zoom, perfiles, importación de CSV de prueba, exportación de CSV, escenarios económicos, formulario, navegación y descargas integradas de PDF/PPTX/guion. Simulación de fallo de red y respuesta de catálogo de prueba: filtros por misión y selección de fecha correctos. No se detectaron excepciones JS en estas pruebas. La apertura file:// y la conexión real están bloqueadas en el entorno de verificación; la descarga de escenas y rásteres reales queda pendiente. No se han recuperado observaciones reales.
- Memoria de 18 páginas actualizada (p. 12), presentación de 12 diapositivas con notas y guion de defensa de 10 minutos (2:30 por integrante). Guion oral en `entrega/BCN_Fresca_Guion_Defensa_10min.pdf` (ruta desde la raíz).
