# Gantt — BCN Fresca
## Calendario académico (línea base, no avance real)
```mermaid
gantt
    title Entrega académica 17/12/2026
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Preparación
    Contexto y revisión bibliográfica :A1, 2026-11-09, 7d
    Fuentes y diagnóstico :A2, 2026-11-16, 7d
    Zonas y alternativas :A3, 2026-11-23, 7d
    Charter, WBS, cronograma, RACI :A4, 2026-11-30, 7d
    Presupuesto, riesgos e impacto :A5, 2026-12-07, 5d
    Gobernanza y comunicación :A6, 2026-12-07, 6d
    Prototipo y pruebas :A7, 2026-12-10, 5d
    Integración y revisión crítica :A8, 2026-12-14, 2d
    Ensayo y ajustes finales :A9, 2026-12-16, 1d
    Entrega y presentación (fecha de entrega) :A10, 2026-12-17, 1d
```
## Ejecución futura (PERT, fechas exclusivas)
```mermaid
gantt
    title Piloto municipal hipotético 2027
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Implementación
    Diagnóstico y selección de emplazamiento :crit, T1, 2027-03-01, 21d
    Consulta vecinal y diseño accesible :T2, 2027-03-22, 21d
    Permisos y financiación :crit, T3, 2027-03-22, 35d
    Compras y fabricación :crit, T4, 2027-04-26, 28d
    Mediciones de referencia y datos :T5, 2027-03-22, 21d
    Dashboard y validación de datos :T6, 2027-04-12, 21d
    Instalación y recepción técnica :crit, T7, 2027-05-24, 14d
    Activación y formación :crit, T8, 2027-06-07, 7d
    Seguimiento durante verano :crit, T9, 2027-06-14, 70d
    Evaluación y decisión de escala :crit, T10, 2027-08-23, 14d
```

Ruta crítica: T1 → T3 → T4 → T7 → T8 → T9 → T10. 27 semanas.
