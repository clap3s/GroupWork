# Illa de calor urbana a Barcelona
## Memòria del projecte de gestió

**Proposta:** Barcelona Fresca — diagnosi territorial i disseny d'una intervenció pilot  
**Equip:** Biel, Arnau, Clàudia i Elsa  
**Àmbit:** Barcelona  
**Període planificat al repositori:** 09/11/2026–18/01/2027  
**Tipus:** estudi, proposta de gestió i prototip; no inclou l'execució física d'obres.

> **Nota de rigor:** aquest document diferencia dades verificades, propostes metodològiques i estimacions. No presenta com a resultats reals mesures que encara no s'han fet. Les zones de Barcelona són candidates d'anàlisi, no un rànquing de les més caloroses.

## Resum executiu

La calor urbana és un repte per a la salut, el confort i la sostenibilitat de Barcelona. La forma urbana, les superfícies impermeables, la poca ombra i la distribució desigual de vegetació poden generar diferències tèrmiques entre carrers i barris. La vulnerabilitat també depèn de l'edat, la salut, les condicions de l'habitatge i l'accés a espais frescos.

El projecte proposa identificar àrees prioritàries mitjançant dades de temperatura, vegetació, morfologia urbana i vulnerabilitat social. A partir de la diagnosi, l'equip compararà alternatives i dissenyarà una intervenció pilot basada en infraestructura verda i ombra. Els resultats acadèmics seran una memòria de gestió, una planificació Gantt/Kanban, una estimació de costos i riscos i un prototip web.

No es promet una reducció concreta de temperatura abans de mesurar-la. L'impacte s'avaluarà amb un disseny de seguiment abans/després i, si és possible, amb un punt de control comparable.

## 1. Context i problema

### 1.1 Definició

L'illa de calor urbana és el fenomen pel qual determinades àrees urbanitzades presenten temperatures superiors a les del seu entorn menys urbanitzat. Hi contribueixen l'emmagatzematge de calor en materials com l'asfalt i el formigó, la geometria dels carrers i edificis, la menor evapotranspiració quan hi ha poca vegetació i la calor generada per activitats humanes.

Cal distingir:
- **Temperatura de l'aire:** mesurada amb instruments meteorològics adequats.
- **Temperatura de superfície:** temperatura de paviments, teulades i altres superfícies, estimable amb teledetecció.
- **Confort/estrès tèrmic:** resposta de les persones, condicionada també per radiació, humitat, vent, roba, activitat i característiques personals.

Una imatge tèrmica de satèl·lit no equival directament a la temperatura que experimenta una persona al carrer.

### 1.2 Problema de gestió

La ciutat necessita decidir on convé actuar primer i quina combinació de mesures és adequada per a cada espai. Una actuació uniforme pot ser menys eficient que una priorització basada en dades i criteris d'equitat.

**Pregunta central:** com podem identificar i prioritzar espais públics de Barcelona on una intervenció d'ombra i infraestructura verda pugui millorar el confort tèrmic, especialment per a la població més vulnerable?

### 1.3 Causes i conseqüències

**Causes directes:** poca ombra; escassetat o distribució desigual de vegetació; paviments i façanes que acumulen calor; configuració urbana que limita la ventilació; elevada exposició solar.

**Factors socials:** edat, salut, qualitat de l'habitatge, situació socioeconòmica, ocupació a l'aire lliure i distància a espais frescos.

**Efectes potencials:** malestar i estrès tèrmic; més risc per a persones vulnerables; menor ús de l'espai públic; increment de la demanda de refrigeració i desigualtat ambiental.

## 2. Objectius

### 2.1 Objectiu general

Dissenyar una proposta de gestió urbana basada en dades per identificar àrees de Barcelona exposades a la calor i prioritzar una intervenció pilot sostenible que millori el confort tèrmic i l'equitat ambiental.

### 2.2 Objectius específics

1. Explicar les causes i els efectes de la calor urbana amb fonts fiables.
2. Recopilar i documentar dades climàtiques, territorials i socials.
3. Comparar àrees candidates amb criteris transparents.
4. Analitzar almenys tres alternatives d'intervenció.
5. Seleccionar una proposta pilot segons impacte esperat, cost, viabilitat i manteniment.
6. Desenvolupar un prototip de visualització per comunicar el mètode i els resultats.
7. Definir governança, responsabilitats, calendari, pressupost, riscos i indicadors.

### 2.3 Objectius SMART i acceptació

| Objectiu | Indicador | Criteri d'acceptació |
|---|---|---|
| Recerca | Fitxa de fonts | Mínim 5 fonts revisades |
| Dades | Inventari | Mínim 3 conjunts amb data, escala, variable i limitacions |
| Diagnosi | Comparació territorial | Mínim 3 àrees candidates |
| Alternatives | Matriu multicriteri | Mínim 3 alternatives |
| Prototip | Web demostrativa | Índex explicat i dades d'exemple etiquetades |
| Gestió | Documents | Gantt, WBS, RACI, PERT, pressupost i riscos |
| Comunicació | Presentació | Conclusions i limitacions explicades |

Aquests són criteris de lliurament del treball, no resultats ambientals ja assolits.

## 3. Abast, restriccions i supòsits

**Inclòs:** revisió bibliogràfica, dades disponibles, comparació de zones, alternatives d'adaptació, disseny conceptual d'una intervenció pilot, prototip web, planificació i avaluació.

**Fora de l'abast:** execució d'obra pública, compra de materials, instal·lació permanent de sensors, permisos municipals i afirmacions de reducció tèrmica sense mesurament.

**Supòsits i restriccions:** les dades poden tenir resolucions temporals i espacials diferents; la disponibilitat d'espai, serveis soterrats, accessibilitat i permisos condicionen la viabilitat; la vegetació necessita aigua i manteniment; les dades simulades del prototip han d'estar etiquetades.

## 4. Metodologia de diagnosi

### 4.1 Àrees candidates

Es proposa iniciar la comparació amb àrees de tres districtes de morfologia diversa: Eixample, Nou Barris i Sant Martí. És una selecció exploratòria, no una afirmació que siguin les zones més caloroses. La selecció final s'ha de justificar amb dades comparables.

### 4.2 Variables

- Exposició tèrmica: temperatura de superfície i/o temperatura de l'aire, indicant quina s'utilitza.
- Vegetació: cobertura verda, NDVI o indicador equivalent.
- Ombra: disponibilitat d'ombra a l'espai públic, si hi ha dades.
- Vulnerabilitat: indicadors agregats i no identificables de població sensible.
- Context urbà: densitat, impermeabilització i ús de l'espai.

### 4.3 Índex exploratori de priorització

Es proposa un índex propi amb puntuacions normalitzades de 0 a 100:

**P = 0,35E + 0,25V + 0,25S + 0,15O**

- E = exposició a la calor (35%).
- V = manca de vegetació (25%).
- S = vulnerabilitat social (25%).
- O = manca d'ombra (15%).

Una puntuació alta indica prioritat potencial d'estudi. Els pesos són una decisió metodològica provisional de l'equip, no un índex oficial. Cal justificar-los i fer una anàlisi de sensibilitat. Si una variable no està disponible o no és comparable, no s'ha d'inventar: s'ha de documentar i ajustar el càlcul explícitament.

### 4.4 Procés

1. Registrar font, data, escala, llicència i variable de cada conjunt de dades.
2. Revisar qualitat, valors absents, resolució i període.
3. Harmonitzar les dades a una unitat espacial comuna quan sigui possible.
4. Normalitzar les variables i documentar el mètode.
5. Calcular l'índex i comparar resultats.
6. Variar els pesos per comprovar si el rànquing és robust.
7. Contrastar la interpretació amb fonts locals i, si és possible, consulta ciutadana.

## 5. Alternatives i selecció

| Alternativa | Benefici esperat | Condicions i limitacions |
|---|---|---|
| Arbrat i escocells | Ombra i evapotranspiració | Temps de creixement, espai radicular, aigua i manteniment |
| Estructures d'ombra | Ombra immediata | Cost, permisos i integració urbana |
| Paviments adequats | Pot modificar l'absorció superficial | Cal avaluar reflexió, enlluernament i durabilitat |
| Combinació verda + ombra | Resposta adaptada al lloc | Més coordinació i cost inicial |

**Proposta preferent:** combinació adaptada a l'espai seleccionat: arbrat on hi hagi condicions adequades, ombra artificial quan l'arbrat no sigui immediatament viable i tractament de paviments només després d'avaluar-ne el comportament tèrmic.

La selecció final considerarà impacte esperat, equitat, cost de cicle de vida, viabilitat tècnica, manteniment, consum d'aigua i acceptació veïnal.

## 6. Disseny de la intervenció pilot

La ubicació es determinarà després de la diagnosi. La fitxa de disseny haurà d'incloure: ubicació i justificació amb dades; superfície i població usuària; situació actual d'ombra i vegetació; actuacions i plànol conceptual; espècies i requeriments hídrics; accessibilitat; serveis soterrats i permisos; pla de manteniment; pressupost i calendari.

No s'ha de fixar un nombre d'arbres ni una superfície fins que s'hagi escollit i mesurat l'espai.

## 7. Lliurables

1. Memòria del projecte.
2. Inventari de fonts i dades.
3. Comparació de zones candidates.
4. Matriu d'alternatives.
5. Disseny conceptual de la intervenció pilot.
6. Dashboard/prototip.
7. Gantt, Kanban, WBS, PERT i RACI.
8. Pressupost i registre de riscos.
9. Indicadors d'impacte i pla d'avaluació.
10. Presentació i registre d'ús de la IA.

## 8. Conclusions

La calor urbana no és només una qüestió de temperatura: també és un repte de planificació, salut pública i equitat. Una gestió eficient requereix identificar on coincideixen exposició tèrmica, manca d'ombra i vulnerabilitat, i escollir mesures adequades a les condicions de cada espai.

La contribució del projecte és un procés transparent per passar de les dades a una decisió d'intervenció. El prototip facilita la comunicació, però no substitueix la validació tècnica ni les mesures de camp. El pas següent seria validar la ubicació amb l'Ajuntament, elaborar el projecte executiu, obtenir permisos i mesurar els resultats abans i després.

## 9. Fonts de partida

- Àrea Metropolitana de Barcelona, **Visor de la calor**: https://www.amb.cat/s/es/web/medi-ambient/sostenibilitat/canvi-climatic/visor-de-la-calor
- Ajuntament de Barcelona, **Atles de resiliència – calor**: https://coneixement-eu.bcn.cat/widget/atles-resiliencia/en_index_calor.html
- Ajuntament de Barcelona, **Pla Calor 2025–2035**: consultar el portal municipal i registrar la versió efectivament utilitzada.
- Copernicus: https://climate.copernicus.eu/ i https://dataspace.copernicus.eu/
- Agència de Salut Pública de Barcelona: https://www.aspb.cat/
- Dades obertes de Barcelona: https://opendata-ajuntament.barcelona.cat/

**Abans del lliurament:** afegiu les referències concretes dels conjunts de dades descarregats, la data de consulta, l'any de les dades i els apartats exactes utilitzats. No citeu una font només perquè apareix en aquesta llista si no l'heu consultada.
