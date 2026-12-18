"""Ordena los 20 podcasts por potencial en Facebook: resultados reales de sus clips en Sinergéticos + contenido (capítulos y subtítulos)."""
import json, glob, re, sys, unicodedata, collections, datetime as dt, statistics as st
from pathlib import Path
Y = Path(__file__).parent; M = Y.parent / 'meta'
sys.path.insert(0, str(Y.parent / 'analisis'))
from temas import tema
med = lambda xs: st.median(xs) if xs else 0
def norm(s): return re.sub(r'[^a-z0-9ñ ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', (s or '').lower()) if unicodedata.category(c) != 'Mn' or c == '̃'))
STOP = set('para como esto esta este estos estas pero porque cuando donde quien quienes cual cuales tiene tienen tener hacer hace hacen puede pueden todo toda todos todas nada algo mucho muchos mucha muchas mejor peor solo sobre entre desde hasta tambien nunca siempre cada otro otra otros otras eres somos estan estoy tengo vida cosas gente personas persona mas muy bien mal dice dijo decir significa consejo mensaje mundo marca personal'.split())
def cont(s): return set(w for w in norm(s).split() if len(w) >= 4 and w not in STOP)
# señales en el subtítulo (por cada 1,000 palabras)
SEN = {
 'pareja': r'\b(espos[oa]|marido|pareja|novi[oa]|matrimonio|divorci\w+|infiel\w*|infidelidad\w*|casad[oa]|enamor\w+)\b',
 'hijos': r'\b(hij[oa]s?|niñ[oa]s?|papas?|mamas?|padres|crianza|adolescentes?)\b',
 'salud': r'\b(cancer|enfermedad\w*|diabetes|dormir|sueño|doctor\w*|medic\w+|cuerpo|cerebro|ansiedad|depresion|dolor|hormonas?|diagnostic\w+)\b',
 'dinero': r'\b(dinero|deudas?|tarjeta|credito|sueldo|pesos|dolares|pobres?|pobreza|ric[oa]s?|millon\w*|ahorr\w+|invert\w+|inversion\w*|casa|renta)\b',
 'adiccion': r'\b(carcel|prision|penal|preso|drogas?|adiccion\w*|alcohol\w*|estaf\w+|secuestr\w+|toque fondo|recaid\w+)\b',
 'dios': r'\b(dios|jesus|fe|orar|oracion|iglesia|cielo|infierno|milagros?|biblia|pecado|ate[oa]s?)\b',
 'abstracto': r'\b(abundancia|energia|universo|conciencia|consciencia|vibra\w*|frecuencia|manifest\w+|proposito|mentalidad|mindset|potencial)\b',
 'empresa': r'\b(empresa\w*|lider\w*|equipo|clientes?|ventas|marketing|marca|estrategia|ceo|emprend\w+|negocios?|colaboradores|algoritmo|contenido|youtube|redes)\b',
 'numero': r'\b(\d+|mil|millones?|cien|por ciento)\b',
 'yo': r'\b(me (dijeron|diagnosticaron|dio|corrieron|despidieron|quede|quite|divorcie|case|detuvieron|estafaron)|mi (mama|papa|esposa|esposo|hijo|hija|hermano|abuelo)|perdi|toque fondo)\b',
}
E = {}
for f in glob.glob(str(Y / '*.info.json')):
    d = json.load(open(f)); txt = norm(' '.join(l[7:] for l in (Y / (d['id'] + '.txt')).read_text().split('\n'))); n = len(txt.split())
    num = re.search(r'#\s?(\d{3})', d['title']); inv = [x.strip() for x in d['title'].split('|')]
    caps = [c['title'] for c in d.get('chapters') or [] if 'Untitled' not in c['title'] and not re.search(r'1\+1|marca personal|Mensaje para el mundo|Libro de', c['title'])]
    E[d['id']] = dict(id=d['id'], num=num.group(1) if num else 'vivo', invitado=inv[1] if len(inv) > 1 else 'Miguel Quintana Pali', titulo=inv[0], fecha=d['upload_date'], min=d['duration'] // 60, yt=d.get('view_count') or 0,
                      caps=caps, sen={k: 1000 * len(re.findall(p, txt)) / n for k, p in SEN.items()}, palabras=n)
# clips de Sinergéticos: por voz (hasta 9 nov) o por tanda de fechas (después)
TANDA = [('2026-11-12', '2026-11-14', 'uNGWigIKFz4'), ('2026-11-15', '2026-11-18', 'jP-dlnzw8Hs'), ('2026-11-19', '2026-11-22', '2WC42_-Clhw'), ('2026-11-23', '2026-11-30', '0J8Q2P15moU')]
S = [c for c in json.load(open(Y / 'clips_fb.json')) if c['pag'] == 'SIN' and c['vistas'] > 0]
for c in S:
    c['pod'] = c['pod'] if c['como'] == 'voz' else next((p for a, b, p in TANDA if a <= c['fecha'] <= b), None)
def base(c):
    f = dt.date.fromisoformat(c['fecha'])
    v = [x['vistas'] for x in S if abs((dt.date.fromisoformat(x['fecha']) - f).days) <= 10 and x['pod'] != c['pod']]
    return med(v) or 1
# temas ya virales en el catálogo (más de 300 mil vistas, cualquier año, las dos páginas)
VIR = []
for f in ['js_todo_norm.json', 'todo_norm.json']:
    for v in json.load(open(M / f)):
        if v['vistas'] > 3e5 and len(cont(v['titulo'])) >= 2: VIR.append((cont(v['titulo']), v['vistas'], v['titulo']))
FUERTES = {'Pareja/Infidelidad', 'Hijos/Crianza', 'Salud/Cuerpo', 'Dinero/Pobreza', 'Adicciones/Crimen', 'Espiritual/Místico', 'Historia de vida'}
out = []
for e in E.values():
    C = [c for c in S if c['pod'] == e['id']]; r = [c['r10'] for c in C if c['r10'] is not None]
    rel = [c['vistas'] / base(c) for c in C]
    prob = []
    for cap in e['caps']:
        a = cont(cap)
        if len(a) < 2: continue
        m = max(((len(a & b) / len(a | b), vv, t) for b, vv, t in VIR if len(a & b) >= 2), default=(0, 0, ''))
        if m[0] >= 0.5: prob.append((cap, m[2], m[1]))
    tc = collections.Counter(tema(c) for c in e['caps'])
    e |= dict(clips=len(C), r10=med(r), p50=sum(x >= .5 for x in r) / len(r) if r else None, sobre100=sum(c['vistas'] > 1e5 for c in C), minutos=sum(c['ms'] for c in C) / 6e7,
              rel=med(rel), rel_top=max(rel, default=0), largos=sum(c['dur'] >= 300 for c in C), top=sorted(C, key=lambda c: -c['ms'])[:3],
              caps_fuertes=sum(n for k, n in tc.items() if k in FUERTES) / max(1, len(e['caps'])), temas=tc.most_common(4), probados=prob)
    out.append(e)
json.dump([{k: v for k, v in e.items() if k != 'top'} | {'top': [(c['titulo'], c['vistas'], c['dur'], c['r10']) for c in e['top']]} for e in out], open(Y / 'ranking.json', 'w'), ensure_ascii=False, indent=1)
print('ep   fecha    min  YT    | clips  r10  %r10≥.5  >100K  minK  rel  relTop largos | caps  %fuertes probados | pareja hijos salud dinero adic dios | abstr empresa | num  yo')
for e in sorted(out, key=lambda e: e['fecha'], reverse=True):
    s = e['sen']
    print(f"{e['num']:>4} {e['fecha'][4:]} {e['min']:4} {e['yt'] // 1000:4}K | {e['clips']:3} {e['r10']:.2f} {100 * e['p50'] if e['p50'] is not None else 0:5.0f}% {e['sobre100']:4} {e['minutos']:7.0f} {e['rel']:5.1f} {e['rel_top']:6.0f} {e['largos']:3} | {len(e['caps']):3} {100 * e['caps_fuertes']:5.0f}% {len(e['probados']):4} | {s['pareja']:5.1f} {s['hijos']:5.1f} {s['salud']:5.1f} {s['dinero']:5.1f} {s['adiccion']:4.1f} {s['dios']:5.1f} | {s['abstracto']:5.1f} {s['empresa']:5.1f} | {s['numero']:4.1f} {s['yo']:4.1f}  {e['invitado'][:22]}")
print()
for e in sorted(out, key=lambda e: e['fecha'], reverse=True):
    if e['probados']: print(f"#{e['num']} {e['invitado'][:20]}: " + ' · '.join(f"«{c[:38]}» ≈ «{t[:38]}» ({v / 1e6:.1f}M)" for c, t, v in sorted(e['probados'], key=lambda x: -x[2])[:4]))
