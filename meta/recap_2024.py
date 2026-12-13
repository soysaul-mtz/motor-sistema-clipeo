"""Recap ene–sep 2024 (ventana de mayor monetización): reels vs ganancias, por mes y por página."""
import json, ast, statistics as st, datetime as dt
from collections import defaultdict
G = json.load(open('ganancias_3_anos.json'))
ARCH = {'js': 'js_2024_historial_reels.json', 'sinergeticos': '2024_historial_reels.json'}
med = lambda x: st.median(x) if x else 0
def ret(r, seg):
    g = r.get('post_video_retention_graph')
    if not g: return None
    g = ast.literal_eval(g) if isinstance(g, str) else g
    pts = [g[k] for k in sorted(g, key=int)]; L = r.get('length') or 0
    if len(pts) < 2 or not L: return None
    x = seg / L * (len(pts) - 1)
    if x >= len(pts) - 1: return pts[-1]
    i = int(x); return pts[i] + (x - i) * (pts[i + 1] - pts[i])
out = {}
for nom, f in ARCH.items():
    R = json.load(open(f)); print(f'\n===== {nom.upper()}  ({len(R)} reels) =====')
    for r in R:
        r['plays'] = r.get('blue_reels_play_count') or 0; r['mes'] = r['created_time'][:7]
        r['visto_min'] = (r.get('post_video_view_time') or 0) / 60000
    por = defaultdict(list)
    for r in R: por[r['mes']].append(r)
    ganancia = defaultdict(float)
    for d, v in G[nom].items():
        if '2024-01' <= d[:7] <= '2024-09': ganancia[d[:7]] += v or 0
    print(f"{'mes':8}{'reels':>6}{'plays tot':>12}{'mediana':>9}{'dur med':>8}{'<30s %':>7}{'>120s %':>8}{'vistos s':>9}{'r3':>6}{'r10':>6}{'min vistos':>11}{'$ mes':>8}{'$/1000 plays':>13}")
    for m in sorted(por):
        rs = por[m]; P = sum(r['plays'] for r in rs); L = [r['length'] or 0 for r in rs]
        r3 = [x for x in (ret(r, 3) for r in rs) if x is not None]; r10 = [x for x in (ret(r, 10) for r in rs) if x is not None]
        av = [(r.get('post_video_avg_time_watched') or 0) / 1000 for r in rs if r['plays']]
        mv = sum(r['visto_min'] for r in rs)
        print(f"{m:8}{len(rs):>6}{P:>12,}{med([r['plays'] for r in rs]):>9.0f}{med(L):>8.0f}{100*sum(l<30 for l in L)/len(L):>7.0f}{100*sum(l>120 for l in L)/len(L):>8.0f}"
              f"{med(av):>9.1f}{med(r3):>6.2f}{med(r10):>6.2f}{mv:>11,.0f}{ganancia[m]:>8.0f}{1000*ganancia[m]/max(P,1):>13.2f}")
    print('\n  Top 12 reels del periodo por plays:')
    for r in sorted(R, key=lambda r: -r['plays'])[:12]:
        d = (r.get('description') or r.get('title') or '').replace('\n', ' ')[:70]
        print(f"   {r['created_time'][:10]} {r['plays']:>10,} {r['length'] or 0:5.0f}s r10={ret(r,10) if ret(r,10) is not None else float('nan'):.2f} | {d}")
    out[nom] = {m: {'reels': len(por[m]), 'plays': sum(r['plays'] for r in por[m]), 'ganancia': ganancia[m]} for m in por}
json.dump(out, open('recap_2024.json', 'w'), indent=1)
