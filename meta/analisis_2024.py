"""Diagnóstico ene–sep 2024 con TODOS los videos (reels cortos + clips largos). Lee *2024_videos.json."""
import ast, json, re, sys, collections, statistics as st, datetime as dt
from pathlib import Path
M = Path(__file__).parent
sys.path.insert(0, str(M.parent / 'analisis'))
from temas import tema, patron

LEET = str.maketrans('43105', 'aeios')
def desleet(t):
    return re.sub(r'\b(?=\w*[a-zA-Záéíóúñ])(?=\w*\d)[\w*]+\b', lambda m: m.group(0).translate(LEET).replace('*', ''), t)
def titulo(v):
    t = (v.get('description') or v.get('title') or '').split('\n')[0]
    t = re.sub(r'👉.*', '', t); t = re.sub(r'#\S+', '', t)
    return t.strip()
def dic(x):
    if isinstance(x, dict): return x
    try: return ast.literal_eval(x) if x else {}
    except Exception: return {}
def ret(g, L, t):
    g = dic(g)
    if not g or not L: return None
    p = [g[k] for k in sorted(g, key=int)]; n = len(p)
    if n < 3: return None
    i = t / L * (n - 1)
    if i >= n - 1: return p[-1]
    a = int(i); return p[a] + (i - a) * (p[a + 1] - p[a])
I = lambda x: int(float(x or 0))

def cargar(pre, nombres=('2024',)):
    out, vistos = [], set()
    crudos = [v for n in nombres for v in json.load(open(M / (pre + n + '_videos.json')))]
    for v in crudos:
        if v['id'] in vistos or 'error' in v: continue
        vistos.add(v['id'])
        L = float(v.get('length') or 0); reel = '/reel/' in v.get('permalink_url', '')
        r = {'id': v['id'], 'fecha': v['created_time'][:10], 'hora': v['created_time'][11:13], 'mes': v['created_time'][:7], 'dur': L,
             'tipo': 'reel' if reel else 'clip', 'titulo': titulo(v), 'comenta': 'comenta la palabra' in (v.get('description') or '').lower()}
        if reel:
            soc = dic(v.get('post_video_social_actions')); lik = dic(v.get('post_video_likes_by_reaction_type'))
            r |= {'vistas': I(v.get('blue_reels_play_count')), 'ms': I(v.get('post_video_view_time')), 'avg': I(v.get('post_video_avg_time_watched')) / 1000,
                  'r3': ret(v.get('post_video_retention_graph'), L, 3), 'r10': ret(v.get('post_video_retention_graph'), L, 10), 'r30': ret(v.get('post_video_retention_graph'), L, 30),
                  'comp': soc.get('SHARE', 0), 'coment': soc.get('COMMENT', 0), 'reac': sum(lik.values()), 'seg': I(v.get('post_video_followers'))}
        else:
            soc = dic(v.get('total_video_stories_by_action_type'))
            r |= {'vistas': I(v.get('total_video_views')), 'ms': I(v.get('total_video_view_total_time')), 'avg': I(v.get('total_video_avg_time_watched')) / 1000,
                  'v10': I(v.get('total_video_10s_views')), 'v30': I(v.get('total_video_30s_views')), 'v60': I(v.get('total_video_60s_excludes_shorter_views')),
                  'completos': I(v.get('total_video_complete_views')), 'pagadas': I(v.get('total_video_views_paid')), 'plays': I(v.get('total_video_play_count')),
                  'r3': ret(v.get('total_video_retention_graph'), L, 3), 'r10': ret(v.get('total_video_retention_graph'), L, 10), 'r30': ret(v.get('total_video_retention_graph'), L, 30), 'r60': ret(v.get('total_video_retention_graph'), L, 60),
                  'comp': soc.get('share', 0), 'coment': soc.get('comment', 0), 'reac': soc.get('like', 0),
                  'pais': dic(v.get('total_video_view_time_by_country_id')), 'edad': dic(v.get('total_video_view_time_by_age_bucket_and_gender'))}
        r['tema'] = tema(desleet(r['titulo'])); r['patron'] = patron(desleet(r['titulo']))
        out.append(r)
    return out

def corr(a, b):
    if len(a) < 3: return float('nan')
    ma, mb = st.mean(a), st.mean(b); da = sum((x - ma) ** 2 for x in a); db = sum((y - mb) ** 2 for y in b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (da * db) ** .5 if da and db else float('nan')
med = lambda xs: st.median(xs) if xs else 0

if __name__ == '__main__':
    G = json.load(open(M / 'ganancias_3_anos.json'))
    res = {}
    for nom, pre, gk in [('JS', 'js_', 'js'), ('SIN', '', 'sinergeticos')]:
        V = cargar(pre); g = G[gk]
        gm = collections.defaultdict(float)
        for d, x in g.items(): gm[d[:7]] += x or 0
        print(f"\n################ {nom}: {len(V)} videos ({sum(v['tipo'] == 'clip' for v in V)} clips, {sum(v['tipo'] == 'reel' for v in V)} reels)")
        print('mes     | CLIPS n  vistas3s M  vistas60s M  min vistos M  dur  r10 | REELS n  plays M  min M  r10 | $ mes | $ por 1000 v60 | $ por 1000 min totales')
        filas = []
        for m in sorted(set(v['mes'] for v in V)):
            C = [v for v in V if v['mes'] == m and v['tipo'] == 'clip']; R = [v for v in V if v['mes'] == m and v['tipo'] == 'reel']
            cv, c60, cm = sum(v['vistas'] for v in C), sum(v['v60'] for v in C), sum(v['ms'] for v in C) / 60000
            rv, rm = sum(v['vistas'] for v in R), sum(v['ms'] for v in R) / 60000
            f = dict(mes=m, clips=len(C), clip_vistas=cv, clip_v60=c60, clip_min=cm, reels=len(R), reel_plays=rv, reel_min=rm, usd=gm[m],
                     clip_dur=med([v['dur'] for v in C]), clip_r10=med([v['r10'] for v in C if v['r10'] is not None]), reel_r10=med([v['r10'] for v in R if v['r10'] is not None]),
                     clip_med=med([v['vistas'] for v in C]), reel_med=med([v['vistas'] for v in R]))
            filas.append(f)
            print(f"{m} | {len(C):4} {cv / 1e6:9.1f} {c60 / 1e6:10.2f} {cm / 1e6:10.2f} {f['clip_dur']:6.0f} {f['clip_r10']:.2f} | {len(R):4} {rv / 1e6:7.1f} {rm / 1e6:6.2f} {f['reel_r10']:.2f} | {gm[m]:7.0f} | {1000 * gm[m] / c60 if c60 else 0:6.2f} | {1000 * gm[m] / (cm + rm) if cm + rm else 0:6.2f}")
        X = [f for f in filas if f['mes'] <= '2024-09']
        print('correlación mensual del $ con:', {k: round(corr([f['usd'] for f in X], [f[k] for f in X]), 2) for k in ['clips', 'clip_vistas', 'clip_v60', 'clip_min', 'reels', 'reel_plays', 'reel_min']})
        # diario: $ del día vs lo publicado en los 4 días previos
        dias = sorted(d for d in g if '2024-01-05' <= d <= '2024-09-30')
        def ventana(campo, tipo, n=4):
            pd = collections.defaultdict(float)
            for v in V:
                if v['tipo'] == tipo: pd[v['fecha']] += v.get(campo, 0)
            return [sum(pd[(dt.date.fromisoformat(d) - dt.timedelta(days=k)).isoformat()] for k in range(n)) for d in dias]
        gd = [g[d] or 0 for d in dias]
        print('correlación DIARIA del $ con lo publicado en los 4 días previos:', {f"{t}.{c}": round(corr(gd, ventana(c, t)), 2) for t, c in [('clip', 'vistas'), ('clip', 'v60'), ('clip', 'ms'), ('reel', 'vistas'), ('reel', 'ms')]})
        res[nom] = filas
        json.dump(V, open(M / (pre + '2024_videos_norm.json'), 'w'), ensure_ascii=False)
    json.dump(res, open(M / 'diagnostico_2024.json', 'w'), ensure_ascii=False, indent=1)
