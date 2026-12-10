# Gestió del projecte — Illa de calor urbana a Barcelona

## 1. Project Charter

| Camp | Definició |
|---|---|
| Nom | Illa de calor urbana a Barcelona |
| Proposta | Diagnosi territorial i disseny d'una intervenció pilot |
| Coordinació | Biel |
| Equip | Biel, Arnau, Clàudia i Elsa |
| Àmbit | Barcelona |
| Inici planificat | 09/11/2026 |
| Final planificat | 18/01/2027 |
| Beneficiaris | Ciutadania, especialment persones vulnerables a la calor |
| Resultat | Memòria, diagnosi, proposta, prototip i presentació |
| Restricció | No s'executen obres reals en aquest treball |

### Criteris d'èxit
- Problema, abast i objectius definits.
- Fonts i dades documentades.
- Àrees candidates comparades amb un mètode reproduïble.
- Alternatives valorades i intervenció pilot justificada.
- Prototip demostrable i etiquetat correctament.
- Gantt, Kanban, WBS, PERT, RACI, pressupost i riscos complets.
- Memòria i presentació revisades per tot l'equip.

Biel coordina el calendari. Les decisions sobre mètode, zona i proposta s'aproven entre els quatre membres. Si no hi ha consens, es documenten les opcions i es decideix per majoria.

## 2. WBS — Work Breakdown Structure

| Codi | Paquet de treball | Resultat verificable | Responsable |
|---|---|---|---|
| 1.1 | Definir problema i abast | Fitxa de projecte | Biel |
| 1.2 | Objectius i criteris | Matriu SMART | Biel + equip |
| 2.1 | Revisió científica | Resum de fonts | Arnau |
| 2.2 | Inventari de dades | Catàleg de dades | Arnau |
| 3.1 | Anàlisi de temperatura i vegetació | Taula/mapa | Clàudia |
| 3.2 | Anàlisi de vulnerabilitat | Indicadors agregats | Clàudia |
| 3.3 | Comparació de zones | Matriu de priorització | Clàudia + Arnau |
| 4.1 | Comparar alternatives | Matriu multicriteri | Elsa + equip |
| 4.2 | Dissenyar intervenció pilot | Fitxa conceptual | Elsa |
| 5.1 | Dissenyar dashboard | Prototip web | Elsa |
| 5.2 | Validar prototip | Registre de proves | Equip |
| 6.1 | Pressupost i riscos | Taules econòmiques i de riscos | Biel |
| 6.2 | Impacte i indicadors | Teoria del Canvi | Equip |
| 7.1 | Memòria | Informe final | Equip |
| 7.2 | Presentació | Diapositives i guió | Equip |

## 3. Cronograma i dependències

Es conserven les dates del GANTT.md del repositori. Les tasques coincidents s'executen en paral·lel.

| ID | Tasca | Inici | Dies | Dependència |
|---|---|---:|---:|---|
| A | Estudi del fenomen | 09/11/2026 | 7 | — |
| B | Buscar informació i dades | 16/11/2026 | 7 | A |
| C | Identificar zones afectades | 23/11/2026 | 7 | B |
| D | Analitzar causes | 23/11/2026 | 7 | B |
| E | Investigar solucions | 30/11/2026 | 7 | C, D |
| F | Escollir proposta | 07/12/2026 | 7 | E |
| G | Dissenyar prototip | 14/12/2026 | 14 | F |
| H | Avaluar proposta | 28/12/2026 | 7 | G |
| I | Preparar documentació | 04/01/2027 | 7 | H |
| J | Preparar presentació | 11/01/2027 | 7 | I |

**Fita de tancament proposada:** 18/01/2027. Si el professor ha indicat una data diferent, preval la data oficial.

## 4. PERT i ruta crítica

Per calcular PERT calen tres durades per activitat: optimista (O), més probable (M) i pessimista (P). La durada esperada és:

**TE = (O + 4M + P) / 6**

El repositori només conté durades planificades, no estimacions O/M/P; per tant, no s'inventen valors. Xarxa de dependències:

~~~mermaid
flowchart TD
 A["A Estudi del fenomen"] --> B["B Recerca de dades"]
 B --> C["C Identificar zones"]
 B --> D["D Analitzar causes"]
 C --> E["E Investigar solucions"]
 D --> E
 E --> F["F Seleccionar proposta"]
 F --> G["G Dissenyar prototip"]
 G --> H["H Avaluar"]
 H --> I["I Documentació"]
 I --> J["J Presentació"]
~~~

C i D són paral·leles. La seqüència A-B-(C/D)-E-F-G-H-I-J determina la durada. La ruta crítica definitiva s'ha de recalcular si canvien les durades o dependències.

## 5. Matriu RACI

R = executa; A = respon del resultat; C = consultat; I = informat.

| Activitat | Biel | Arnau | Clàudia | Elsa |
|---|---|---|---|---|
| Coordinació i calendari | A/R | I | I | I |
| Recerca del fenomen | C | A/R | C | I |
| Recollida de dades | C | A/R | C | I |
| Anàlisi territorial | C | C | A/R | I |
| Anàlisi de causes | I | C | A/R | I |
| Alternatives i solucions | C | C | C | A/R |
| Prototip | C | I | C | A/R |
| Pressupost i riscos | A/R | C | C | C |
| Avaluació | A | R | R | R |
| Memòria i presentació | A | R | R | R |

## 6. Seguiment Kanban

Les columnes són PENDENT, EN PROCÉS i COMPLETAT. Una tasca només es mou a completada quan hi ha un resultat revisable al repositori.

**Definition of Done:**
- El resultat existeix al repositori.
- La font i la data consten quan hi ha dades externes.
- Un altre membre l'ha revisat.
- Els supòsits i les limitacions estan documentats.

**Seguiment:** reunió setmanal de 15–20 minuts. Cada membre informa què ha acabat, què farà i quin bloqueig té. Biel actualitza el tauler i el registre de decisions.

## 7. Control de canvis

Qualsevol canvi en abast, data final o pressupost s'anota amb descripció, motiu, impacte en temps/cost/qualitat, responsable i decisió de l'equip. Els canvis importants s'aproven entre els quatre membres abans d'actualitzar els documents.
