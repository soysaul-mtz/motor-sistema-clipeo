import openpyxl, re, datetime, sys
from pathlib import Path
D = Path(__file__).parent.parent/'datos'

def num(v):
    if v is None: return None
    if isinstance(v,(int,float)): return float(v)
    s=str(v).replace('$','').replace(',','').strip()
    try: return float(s)
    except: return None

def limpiar_titulo(t):
    t=str(t or '').split('\n')[0]
    t=re.split(r'\s*#|\s*👉',t)[0]
    return t.strip()

def fb(hoja, semestre):
    wb=openpyxl.load_workbook(D/'virales_actuales.xlsx',data_only=True)
    ws=wb[hoja]; filas=list(ws.iter_rows(values_only=True))
    hi=next(i for i,r in enumerate(filas) if r and 'Título' in [str(x).strip() if x else '' for x in r])
    head=[str(x).strip() if x else '' for x in filas[hi]]
    def col(nombre):
        return next(i for i,h in enumerate(head) if h.startswith(nombre))
    ct,cd,cv,ca,ci=col('Título'),col('Duración'),col('Visualizaciones'),col('Alcance'),col('Ingresos')
    ctipo=next((i for i,h in enumerate(head) if h.startswith('Tipo')),None)
    out=[]
    for r in filas[hi+1:]:
        if not r or not r[ct]: continue
        v,ing,dur=num(r[cv]),num(r[ci]),num(r[cd])
        if not v or ing is None or not dur: continue
        out.append(dict(titulo=limpiar_titulo(r[ct]),dur=dur,vistas=v,alcance=num(r[ca]),ing=ing,
                        tipo=(r[ctipo] if ctipo is not None else None),sem=semestre))
    return out
