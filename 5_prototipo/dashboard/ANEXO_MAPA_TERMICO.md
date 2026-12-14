# Anexo técnico — Mapa térmico BCN Fresca (v2)

**Entrega: 17/12/2026.** El nuevo mapa coroplético amplía el demostrador digital; no cambia el coste, la planificación ni la elección provisional del piloto. Los 73 barrios pueden seleccionarse, ampliarse y compararse. Los candidatos son Ciutat Meridiana (55), el Raval (1) y el Besòs i el Maresme (70).

## Uso
1. Abrir `dashboard.html` en un navegador moderno. El mapa y la comparación funcionan sin conexión en modo demostración. **Las cifras iniciales son ficticias**, no datos medidos ni estimaciones científicas.
2. Para obtener observaciones, elegir una fecha de captura (por defecto 2019-07-06, fecha del estudio de SIGTE) y pulsar «Cargar datos Landsat». La consulta requiere conexión a GitHub, Microsoft Planetary Computer y jsDelivr; su disponibilidad, permisos CORS y existencia de una escena válida condicionan el resultado. Si la operación no funciona, el panel informa del error y conserva el modo anterior; no sustituye los datos reales por valores ficticios sin avisar.
3. Si no funciona la consulta en navegador, ejecutar el script alternativo desde esta carpeta con Python 3.10+:
   ```bash
   python -m pip install -r requirements.txt
   python calcular_lst.py --date 2019-07-06 --out temperaturas_bcn.csv
   ```
   Importar el CSV en «Datos, metodología e importación / exportación». Puede necesitarse otra fecha de paso despejado. El script no necesita credenciales, pero depende de servicios públicos externos. Si no hay observaciones válidas, termina con error en lugar de inventar resultados.
4. Al importar un CSV propio, emplear `barrio_id,lst_c,fecha,fuente,pixeles_validos` (se admiten columnas extra; el último campo es opcional; separador coma y decimal punto; fecha y fuente únicas). El archivo importado debe contener datos de origen verificable. Los valores importados no se validan de forma independiente. La opción de exportación guarda también el tipo de datos.

## Metodología y cautelas
- Geometría visual simplificada de los 73 barrios: CartoBCN, copia GeoJSON de 2020 de `martgnz/bcn-geodata`. El cálculo remoto y el script utilizan los límites originales sin simplificar. Los límites deben contrastarse con el catálogo municipal si se requiere cartografía administrativa actualizada.
- Producto Landsat 8/9 Collection 2 Level 2 ST_B10 (asset `lwir11`), con `QA_PIXEL`, consultado en Microsoft Planetary Computer. Selección de una escena que cubra la ciudad, priorizando menor cobertura nubosa de la escena. La fecha es de adquisición UTC, no de hoy.
- Conversión DN a Celsius: `DN × 0.00341802 + 149 − 273.15`. Se utiliza la media aritmética de los píxeles válidos cuyo centro está dentro del polígono. Se eliminan relleno, nubes, cirros, sombras, nieve y agua (bits 0–5 y 7). Se exige un mínimo de 10 píxeles válidos y 25% de cobertura espacial; los barrios sin cobertura suficiente quedan grises. La cuadrícula tiene 30 m de tamaño de píxel; la resolución térmica nativa es aproximadamente 100 m. La media del panel de comparación es la media **no ponderada** de las medias de barrios disponibles, no la media territorial de Barcelona.
- La LST mide las superficies visibles (pavimentos, tejados y vegetación), no la temperatura del aire ni exclusivamente la del asfalto. La captura de un día no equivale a una media anual o estacional. No basta para evaluar el confort térmico peatonal; se combina con vulnerabilidad social y viabilidad de intervención. Para la intervención real se necesitan mediciones de campo.
- El estudio de SIGTE (UdG) documentó valores por píxel de 27,3–56,1 °C el 6 de julio de 2019 a las 10:30 UTC, cuando el aire estaba a 26 °C. Su método de procesamiento es distinto del producto estándar USGS; no se atribuyen al estudio las cifras ficticias del mapa ni medias no recuperadas.

## Fuentes
- Garcia-Lozano, C., Péliová, A., y Sitjar, J. (2021). *How do green areas influence the temperature of cities? Web map to help local decision making about cities and the climate emergency*. AGILE GIScience Series 2, 27. https://doi.org/10.5194/agile-giss-2-27-2021
- Visor SIGTE: https://mapscloud.udg.edu/sigtedataviz2019/
- AMB, Diagnosi i temperatura de superfície: https://www.amb.cat/s/web/medi-ambient/sostenibilitat/canvi-climatic/visor-de-la-calor/diagnosi.html
- USGS: https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature
- Microsoft Planetary Computer: https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2
- Límites CartoBCN: https://github.com/martgnz/bcn-geodata/tree/master/barris y https://opendata-ajuntament.barcelona.cat/data/dataset/20170706-districtes-barris

## Verificación y límites pendientes
Pruebas locales Chromium: 73 polígonos, selección por clic y desplegable, zoom, cambio de escenarios originales, importación de CSV de prueba, retorno a simulación, visualización móvil y gestión de error de conexión sin presentar simulación como datos reales. Prueba unitaria Python: escala, máscara de nubes/agua y cobertura insuficiente. No se pudo verificar de extremo a extremo una descarga real Landsat en el entorno de creación (sin acceso a los archivos ráster externos); por ello no se suministra un CSV pretendidamente observado. El equipo debe probar la consulta con conexión, guardar el CSV válido y contrastar el resultado con SIGTE antes de defender cifras reales. La memoria (p. 12) y la presentación se han actualizado para describir la mejora del prototipo.


## Actualización final · navegación integrada
Inicio, Dashboard, Mapa térmico y Webapp Barcelona se integran en cada HTML: navegación mediante pestañas internas, sin depender de rutas a otros archivos. Abrir `index.html` del ZIP o el HTML autónomo descargado en Chrome, Edge o Firefox (no en una vista previa de archivos que bloquee JavaScript). Los documentos PDF y PPTX están incorporados como descargas desde Inicio. Se han probado en Chromium mediante carga local del contenido: navegación y retorno, 73 polígonos, selección, zoom, escenarios, formulario, exportación JSON y descarga PDF. La política del entorno impide abrir directamente una URL file://; tampoco se ha verificado una descarga real Landsat. Los datos iniciales siguen siendo ficticios. La memoria y las 12 diapositivas se han actualizado.

## Versión 3 · 12/12/2026
- Laboratorio satelital: selección Landsat 8, Landsat 9 o ambas misiones; búsqueda de escenas ±15 días, selección de escena y consulta de temperatura histórica. Se utilizan archivos públicos, no conexión directa a satélites. ECOSTRESS se enlaza como fuente complementaria, no integrada.
- Tres escenarios ficticios offline: verano cálido (base), día templado (base −8 °C) y episodio extremo (base +6 °C). No son observaciones ni predicciones. La elección provisional del piloto no se basa en estas cifras.
- Pruebas Chromium mediante carga del contenido: 73 polígonos, selección, zoom, perfiles, importación de CSV de prueba, exportación de CSV, escenarios económicos, formulario, navegación y descargas integradas de PDF/PPTX/guion. Simulación de fallo de red y respuesta de catálogo de prueba: filtros por misión y selección de fecha correctos. No se detectaron excepciones JS en estas pruebas. La apertura file:// y la conexión real están bloqueadas en el entorno de verificación; la descarga de escenas y rásteres reales queda pendiente. No se han recuperado observaciones reales.
- Memoria de 18 páginas actualizada (p. 12), presentación de 12 diapositivas con notas y guion de defensa de 10 minutos (2:30 por integrante). Guion oral en `entrega/BCN_Fresca_Guion_Defensa_10min.pdf` (ruta desde la raíz).

Los CSV exportados en modo ficticio se identifican como simulación y no deben importarse como observaciones. Para cargar datos reales, seleccionar una fecha de adquisición o buscar escenas y elegir una; después pulsar «Cargar datos Landsat». Si falla la red, conservar los datos anteriores y utilizar el script Python cuando haya conexión. Fuente de conversión: https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature .
