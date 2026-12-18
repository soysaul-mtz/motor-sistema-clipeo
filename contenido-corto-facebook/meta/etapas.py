"""Compara etapas (jun 2023 → hoy): volumen, resubidas, duración y temas. Lee *todo_norm.json (de linea_tiempo.py)."""
import json, re, collections, statistics as st
from pathlib import Path
M = Path(__file__).parent
med = lambda xs: st.median(xs) if xs else 0
def n(t): return re.sub(r'\s+', ' ', re.sub(r'[^a-záéíóúñü0-9 ]', '', t.lower())).strip()
ERAS = [('2023 jun–dic', '2023-06', '2023-12'), ('2024 ene–abr', '2024-01', '2024-04'), ('2024 may–ago (pico)', '2024-05', '2024-08'), ('2024 sep–dic', '2024-09', '2024-12'), ('2025 ene–jun', '2025-01', '2025-06'), ('2025 jul–dic', '2025-07', '2025-12'), ('2026 ene–jul', '2026-01', '2026-07'), ('2026 ago–nov (tras hackeo)', '2026-08', '2026-11')]
def marcar(V):
    V = sorted(V, key=lambda v: (v['fecha'], v['hora'])); visto = {}
    for v in V:
        k = n(v['titulo']); v['resub'] = False; v['orig'] = None
        if len(k) >= 15:
            if k in visto: v['resub'] = True; v['orig'] = visto[k]
            else: visto[k] = v
    return V
if __name__ == '__main__':
    G = json.load(open(M / 'ganancias_3_anos.json'))
    for nom, f, gk in [('JS', 'js_todo_norm.json', 'js'), ('SIN', 'todo_norm.json', 'sinergeticos')]:
        V = marcar(json.load(open(M / f)))
        gm = collections.defaultdict(float)
        for d, x in G[gk].items(): gm[d[:7]] += x or 0
        print(f"\n################ {nom}")
        print('etapa | videos/mes | títulos nuevos/mes | % resubidas | % de minutos de resubidas | vistas M/mes | min M/mes | min/vista | $/mes | $/1000 min | resubidas de viral: n, %>100K | nuevos %>100K')
        for et, a, b in ERAS:
            T = [v for v in V if a <= v['mes'] <= b]
            if not T: continue
            meses = len(set(v['mes'] for v in T)); mi = sum(v['ms'] for v in T) / 6e10; vi = sum(v['vistas'] for v in T) / 1e6
            R = [v for v in T if v['resub']]; N = [v for v in T if not v['resub']]
            rv = [v for v in R if v['orig']['vistas'] > 1e5]
            um = [m for m in gm if a <= m <= b]; usd = sum(gm[m] for m in um) / (len(um) or 1)
            print(f"{et:28} | {len(T) / meses:5.0f} | {len(N) / meses:5.0f} | {100 * len(R) / len(T):3.0f}% | {100 * sum(v['ms'] for v in R) / 6e10 / mi if mi else 0:3.0f}% | {vi / meses:6.1f} | {mi / meses:6.1f} | {mi / vi if vi else 0:.2f} | {usd:7.0f} | {usd / (mi / meses) / 1000 if mi else 0:5.2f} | {len(rv):4} {100 * sum(v['vistas'] > 1e5 for v in rv) / len(rv) if rv else 0:3.0f}% | {100 * sum(v['vistas'] > 1e5 for v in N) / len(N) if N else 0:4.1f}%")
        print('\nDuración por etapa: n, mediana de vistas, %>100K, min por vista, % de los minutos   (bandas <30s | 30-60 | 60-120 | 120-180 | 180-300 | >300)')
        for et, a, b in ERAS:
            T = [v for v in V if a <= v['mes'] <= b and v['vistas'] > 0]; tot = sum(v['ms'] for v in T) or 1
            fila = []
            for lo, hi in [(0, 30), (30, 60), (60, 120), (120, 180), (180, 300), (300, 1e9)]:
                S = [v for v in T if lo <= v['dur'] < hi]
                fila.append(f"{len(S):5} {med([v['vistas'] for v in S]) / 1000:5.1f}K {100 * sum(v['vistas'] > 1e5 for v in S) / len(S):4.1f}% {sum(v['ms'] for v in S) / 60000 / (sum(v['vistas'] for v in S) or 1):.2f} {100 * sum(v['ms'] for v in S) / tot:3.0f}%" if S else '   —')
            print(f"{et:28} | " + ' | '.join(fila))
        print('\nTemas por etapa: % de los minutos (y %>100K)')
        temas = [k for k, _ in collections.Counter(v['tema'] for v in V).most_common()]
        print(' ' * 28, ' | '.join(t[:14].ljust(14) for t in temas))
        for et, a, b in ERAS:
            T = [v for v in V if a <= v['mes'] <= b]; tot = sum(v['ms'] for v in T) or 1
            print(f"{et:28} | " + ' | '.join(f"{100 * sum(v['ms'] for v in T if v['tema'] == t) / tot:3.0f}% ({100 * sum(v['vistas'] > 1e5 for v in T if v['tema'] == t) / max(1, sum(v['tema'] == t for v in T)):4.1f}%)".ljust(14) for t in temas))
