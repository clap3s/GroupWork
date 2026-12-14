"""Funciones para evaluar datos reales cuando existan; no simula resultados."""
from statistics import median
def delta_corregida(pre_control,pre_interv,post_control,post_interv):
    if not (len(pre_control)==len(pre_interv) and len(post_control)==len(post_interv)): raise ValueError('Pares incompletos')
    return median(c-i for c,i in zip(post_control,post_interv))-median(c-i for c,i in zip(pre_control,pre_interv))
def porcentaje(n,d):
    return 100*n/d if d else None
if __name__=='__main__': print('Sin mediciones de campo: importar pares reales y validar calidad antes de calcular.')
