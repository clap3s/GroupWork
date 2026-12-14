"""Recalcula presupuesto y VAN desde presupuesto.csv."""
import csv
from pathlib import Path
with (Path(__file__).parent/'presupuesto.csv').open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
inv=sum(float(r['Total EUR']) for r in rows if r['Tipo']=='Inversión')
op=sum(float(r['Total EUR']) for r in rows if r['Tipo']=='Operación anual')
print('Inversión:',inv,'Operación anual:',op,'Año 1:',inv+op)
for name,ci,co in [('Bajo',.8,.8),('Base',1,1),('Alto',1.25,1.3)]:
    i,o=inv*ci,op*co
    print(name,'Año 1:',round(i+o,2),'VAN:',round(-i-sum(o/1.03**t for t in range(1,6)),2))
