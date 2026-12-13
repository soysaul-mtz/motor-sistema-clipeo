"""Asigna cada clip de Facebook (desde 15 sep 2026) al podcast del que salió y resume cómo le fue a cada podcast."""
import json, glob, re, unicodedata, collections, datetime as dt, statistics as st
from pathlib import Path
Y = Path(__file__).parent; M = Y.parent / 'meta'
def norm(s): return re.sub(r'[^a-z0-9ñ ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', (s or '').lower()) if unicodedata.category(c) != 'Mn' or c == '̃'))
STOP = set('para como esto esta este estos estas pero porque cuando donde quien quienes cual cuales tiene tienen tener hacer hace hacen puede pueden todo toda todos todas nada algo mucho muchos mucha muchas mejor peor solo sobre entre desde hasta tambien nunca siempre cada otro otra otros otras eres somos estan estoy tengo vida cosas gente personas persona mas muy bien mal dice dijo decir'.split())
def cont(s): return [w for w in norm(s).split() if len(w) >= 4 and w not in STOP]
E = {}
for f in glob.glob(str(Y / '*.info.json')):
    d = json.load(open(f)); t = (Y / (d['id'] + '.txt')).read_text()
    pal = norm(' '.join(l[7:] for l in t.split('\n'))).split()
    num = re.search(r'#\s?(\d{3})', d['title'])
    E[d['id']] = dict(id=d['id'], titulo=d['title'], fecha=dt.date(int(d['upload_date'][:4]), int(d['upload_date'][4:6]), int(d['upload_date'][6:])), dur=d['duration'], vistas_yt=d.get('view_count'),
                      num=num.group(1) if num else '—', pal=pal, g4=set(zip(pal, pal[1:], pal[2:], pal[3:])), caps=[c['title'] for c in d.get('chapters') or []],
                      pos=collections.defaultdict(list))
    for i, w in enumerate(pal): E[d['id']]['pos'][w].append(i)
def por_titulo(tit, e, vent=150):
    c = list(dict.fromkeys(cont(tit)))
    if len(c) < 2: return 0, len(c)
    # mejor ventana: fracción de palabras del título presentes juntas
    ev = sorted((p, w) for w in c for p in e['pos'].get(w, []))
    mejor, j = 0, 0
    for i in range(len(ev)):
        while ev[i][0] - ev[j][0] > vent: j += 1
        mejor = max(mejor, len({w for _, w in ev[j:i + 1]}))
    cap = max((len(set(c) & set(cont(x))) / len(set(c) | set(cont(x))) for x in e['caps'] if cont(x)), default=0)
    return max(mejor / len(c), 1.0 if cap >= 0.6 else 0), len(c)
def whisper(vid):
    f = M / 'reels' / vid / 'audio.json'
    if not f.exists(): return None
    w = norm(' '.join(s['text'] for s in json.load(open(f))['transcription'])).split()
    return set(zip(w, w[1:], w[2:], w[3:]))
filas = []
for pag, f in [('JS', 'js_todo_norm.json'), ('SIN', 'todo_norm.json')]:
    for v in json.load(open(M / f)):
        if v['fecha'] < '2026-09-15' or v['dur'] < 20: continue
        fd = dt.date.fromisoformat(v['fecha']); mejor = (0, None, '')
        g = whisper(v['id'])
        for e in E.values():
            dias = (fd - e['fecha']).days
            if g and len(g) > 20:
                s = len(g & e['g4']) / len(g)
                if s > mejor[0] and s >= 0.2: mejor = (s + 1, e['id'], 'voz')
            if not (-3 <= dias <= 30): continue
            s, n = por_titulo(v['titulo'], e)
            if (s >= 0.99 or (n >= 4 and s >= 0.75)) and s > mejor[0] - (1 if mejor[2] == 'voz' else 0) and mejor[2] != 'voz':
                mejor = (s, e['id'], 'título')
        filas.append(v | {'pag': pag, 'pod': mejor[1], 'como': mejor[2]})
json.dump([{k: x for k, x in f.items() if k not in ('pais', 'edad')} for f in filas], open(Y / 'clips_fb.json', 'w'), ensure_ascii=False)
print('clips desde 15 sep:', len(filas), '| asignados:', sum(f['pod'] is not None for f in filas), collections.Counter((f['pag'], f['como']) for f in filas))
med = lambda xs: st.median(xs) if xs else 0
for e in sorted(E.values(), key=lambda e: e['fecha'], reverse=True):
    C = [f for f in filas if f['pod'] == e['id']]
    print(f"\n#{e['num']} {e['fecha']} {e['titulo'][:70]} | YT {e['vistas_yt']}")
    for pag in ['SIN', 'JS']:
        P = [f for f in C if f['pag'] == pag]
        if not P: continue
        r = [f['r10'] for f in P if f['r10'] is not None]
        print(f"   {pag}: {len(P)} clips | vistas {sum(f['vistas'] for f in P) / 1e3:.0f}K | min {sum(f['ms'] for f in P) / 6e7:.0f}K | mediana vistas {med([f['vistas'] for f in P]):.0f} | >100K: {sum(f['vistas'] > 1e5 for f in P)} | r10 mediana {med(r):.2f} | con r10≥0.5: {100 * sum(x >= .5 for x in r) / len(r) if r else 0:.0f}% | de 5 min+: {sum(f['dur'] >= 300 for f in P)}")
        for f in sorted(P, key=lambda f: -f['ms'])[:4]:
            print(f"        {f['fecha'][5:]} {f['dur'] / 60:4.1f}min {f['vistas'] / 1e3:7.0f}K vistas {f['ms'] / 6e7:6.0f}K min r10={f['r10'] or 0:.2f} | {f['titulo'][:62]}")
