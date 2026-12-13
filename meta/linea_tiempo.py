"""Línea de tiempo jun 2023 → hoy de las dos páginas con TODOS los videos."""
import json, collections, statistics as st
from analisis_2024 import cargar, M, corr, med
G = json.load(open(M / 'ganancias_3_anos.json'))
if __name__ == '__main__':
    sal = {}
    for nom, pre, gk in [('JS', 'js_', 'js'), ('SIN', '', 'sinergeticos')]:
        V = cargar(pre, ('2023', '2024', '2a', 'dic'))   # dic = lo publicado del 24 nov al 12 dic 2026, leído el 13 dic; lo anterior es la foto del 24 nov
        json.dump(V, open(M / (pre + 'todo_norm.json'), 'w'), ensure_ascii=False)
        gm = collections.defaultdict(float)
        for d, x in G[gk].items(): gm[d[:7]] += x or 0
        print(f"\n################ {nom}: {len(V)} videos")
        print('mes     | n total (reel/normal) | dur med | vistas M | min M | % min por duración <60s / 60-180 / ≥180 | min por vista | r10 med | $ | $/1000 vistas | $/1000 min')
        filas = []
        for m in sorted(set(v['mes'] for v in V)):
            T = [v for v in V if v['mes'] == m]; vi = sum(v['vistas'] for v in T); mi = sum(v['ms'] for v in T) / 60000
            b = [sum(v['ms'] for v in T if lo <= v['dur'] < hi) / 60000 for lo, hi in [(0, 60), (60, 180), (180, 1e9)]]
            f = dict(mes=m, n=len(T), reels=sum(v['tipo'] == 'reel' for v in T), dur=med([v['dur'] for v in T]), vistas=vi, minutos=mi, p_corto=b[0] / mi if mi else 0, p_medio=b[1] / mi if mi else 0, p_largo=b[2] / mi if mi else 0,
                     r10=med([v['r10'] for v in T if v['r10'] is not None]), usd=gm.get(m), n_largo=sum(v['dur'] >= 180 for v in T), n_medio=sum(60 <= v['dur'] < 180 for v in T), n_corto=sum(v['dur'] < 60 for v in T))
            filas.append(f); u = f['usd']
            print(f"{m} | {len(T):4} ({f['reels']:4}/{len(T) - f['reels']:4}) | {f['dur']:4.0f}s | {vi / 1e6:6.1f} | {mi / 1e6:6.1f} | {100 * f['p_corto']:3.0f} / {100 * f['p_medio']:3.0f} / {100 * f['p_largo']:3.0f} | {mi / vi if vi else 0:4.2f} | {f['r10']:.2f} | {u if u is not None else float('nan'):7.0f} | {1000 * u / vi if u and vi else float('nan'):5.2f} | {1000 * u / mi if u and mi else float('nan'):5.2f}")
        sal[nom] = filas
    json.dump(sal, open(M / 'linea_tiempo.json', 'w'), ensure_ascii=False, indent=1)
