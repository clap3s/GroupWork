"""Recalcula PERT en semanas desde pert.csv; orden topológico automático."""
import csv
from pathlib import Path
p=Path(__file__).parent
with (p/'pert.csv').open(encoding='utf-8-sig') as f: tasks=list(csv.DictReader(f))
r={}; todo={t['id']:t for t in tasks}
while todo:
    ready=[k for k,t in todo.items() if all(d in r for d in t['predecesoras'].split(';') if d)]
    if not ready: raise ValueError('Dependencia inválida o ciclo')
    for k in ready:
        t=todo.pop(k); o,m,pe=(float(t[x]) for x in ('optimista_sem','probable_sem','pesimista_sem')); ds=[d for d in t['predecesoras'].split(';') if d]
        e=(o+4*m+pe)/6; es=max((r[d]['ef'] for d in ds),default=0); r[k]=dict(e=e,v=((pe-o)/6)**2,es=es,ef=es+e,ds=ds)
end=max(x['ef'] for x in r.values())
for k in reversed(r):
    x=r[k]; x['lf']=min((y['ls'] for y in r.values() if k in y['ds']),default=end); x['ls']=x['lf']-x['e']; x['slack']=x['ls']-x['es']
print('Duración:',end,'semanas; críticas:',[k for k,x in r.items() if abs(x['slack'])<1e-8])
for k,x in r.items(): print(k,x)
