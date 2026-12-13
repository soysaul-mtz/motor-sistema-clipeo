"""¿Los videos largos eran temas que ya habían pegado en corto? Índice por título normalizado (rápido)."""
import json, re, bisect, collections, statistics as st
from pathlib import Path
M = Path(__file__).parent
def n(t): return re.sub(r'\s+', ' ', re.sub(r'[^a-záéíóúñü0-9 ]', '', t.lower())).strip()
J = json.load(open(M / 'js_todo_norm.json')); S = json.load(open(M / 'todo_norm.json'))
idx = collections.defaultdict(list)   # título -> [(fecha, vistas)] de videos de menos de 5 min, en las dos páginas
for v in J + S:
    v['k'] = n(v['titulo'])
    if len(v['k']) >= 12 and v['dur'] < 300: idx[v['k']].append((v['fecha'], v['vistas']))
def mejor_previo(v):
    ant = [x for f, x in idx.get(v['k'], []) if f < v['fecha']]
    return len(ant), max(ant, default=0)
for pag, V in [('JS', J), ('SIN', S)]:
    for et, a, b, dmin in [('may–ago 2024, 8 min o más', '2024-05', '2024-08', 480), ('2025, 5 min o más', '2025-01', '2025-12', 300), ('2026 ene–jul, 5 min o más', '2026-01', '2026-07', 300), ('2026 ago–nov, 5 min o más', '2026-08', '2026-11', 300)]:
        L = [(v,) + mejor_previo(v) for v in V if a <= v['mes'] <= b and v['dur'] >= dmin and v['vistas'] > 0]
        if not L: continue
        print(f"\n{pag} {et}: {len(L)} videos; con el mismo título antes en corto: {sum(c > 0 for _, c, _ in L)}; ese corto había pasado 100K: {sum(m > 1e5 for _, _, m in L)}")
        for nom, g in [('tema ya probado (>100K en corto)', [f for f in L if f[2] > 1e5]), ('tema sin probar', [f for f in L if f[2] <= 1e5])]:
            if g: print(f"   {nom}: n={len(g)} mediana vistas={st.median([f[0]['vistas'] for f in g]):.0f} %>100K={100 * sum(f[0]['vistas'] > 1e5 for f in g) / len(g):.0f}% %>1M={100 * sum(f[0]['vistas'] > 1e6 for f in g) / len(g):.0f}% miles de min por video={sum(f[0]['ms'] for f in g) / 6e7 / len(g):.0f}")
        if '2024' in et:
            for v, c, m in sorted(L, key=lambda f: -f[0]['ms'])[:12]:
                print(f"      {v['fecha']} {v['dur'] / 60:4.1f}min {v['vistas'] / 1e6:4.1f}M vistas {v['ms'] / 6e10:4.1f}M min | antes en corto: {c} veces, mejor {m / 1e6:.1f}M | {v['titulo'][:55]}")
