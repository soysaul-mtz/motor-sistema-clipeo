"""Cruza la curva de retención de cada reel de podcast con su transcripción.

Salida: retencion_texto.json (por reel) y resumen impreso para el Informe 5.
"""
import ast, json, re, statistics as st
from pathlib import Path

M = Path(__file__).parent
reels = {r['id']: r | {'plays': r.get('blue_reels_play_count') or 0} for r in json.load(open(M / 'historial_reels.json'))}


def curva(r):
    g = r['post_video_retention_graph']
    g = ast.literal_eval(g) if isinstance(g, str) else g
    pts = [g[k] for k in sorted(g, key=int)]
    n, L = len(pts), r['length']
    xs = [i / (n - 1) * L for i in range(n)]

    def R(t):
        if t <= 0:
            return pts[0]
        if t >= L:
            return pts[-1]
        for i in range(1, n):
            if xs[i] >= t:
                a = (t - xs[i - 1]) / (xs[i] - xs[i - 1])
                return pts[i - 1] + a * (pts[i] - pts[i - 1])
    return R


def segmentos(rid):
    f = M / 'reels' / rid / 'audio.json'
    if not f.exists():
        return None
    t = json.load(open(f))['transcription']
    return [(s['offsets']['from'] / 1000, s['offsets']['to'] / 1000, s['text'].strip()) for s in t if s['text'].strip()]


def primeras(segs, hasta=4.0):
    return ' '.join(s[2] for s in segs if s[0] < hasta)


RASGOS = {
    'pregunta': r'¿|\?',
    'numero': r'\d|\b(uno|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|cien|mil|millones?)\b',
    'confesion_yo': r'^\W*(yo|mi|me|cuando yo|a mí)\b',
    'autoridad': r'\b(doctor|médico|estudio|científic|universidad|harvard|me dijo|dijo|según)\b',
    'tu': r'\b(tú|tu|tus|te)\b',
    'conector': r'^\W*(entonces|y|pero|porque|o sea|pues|bueno|este|eh|ahí|así que|que)\b',
    'saludo_contexto': r'\b(hola|bienvenid|hoy tenemos|familia|grabando|episodio)\b',
    'negacion_tajante': r'^\W*(no|nunca|jamás|deja de)\b',
    'superlativo': r'\b(lo peor|lo mejor|la clave|el secreto|el error|la mayor|el mayor|más importante)\b',
    'dinero': r'\b(dinero|millon|rico|pobre|negocio|vender|ventas|empresa)\b',
}


def rasgos(txt):
    t = txt.lower()
    return {k: bool(re.search(v, t)) for k, v in RASGOS.items()}


filas = []
for rid, r in reels.items():
    if not r.get('post_video_retention_graph') or not r.get('length'):
        continue
    segs = segmentos(rid)
    if not segs:
        continue
    R, L = curva(r), r['length']
    # caída relativa por segundo de cada frase (después del arranque)
    frases = []
    for a, b, txt in segs:
        if b - a < 1 or a < 5 or b > L - 3:
            continue
        ra, rb = R(a), R(b)
        if ra <= 0.02:
            continue
        frases.append({'ini': a, 'fin': b, 'txt': txt, 'caida_s': (ra - rb) / ra / (b - a)})
    filas.append({
        'id': rid, 'titulo': (r.get('description') or '').split('\n')[0][:80], 'dur': L, 'plays': r['plays'],
        'replays': r.get('fb_reels_replay_count') or 0,
        'r1': R(1), 'r3': R(3), 'r5': R(5), 'r10': R(10), 'r30': R(30), 'r60': R(60), 'rfin': R(L - 1),
        'avg_s': (r.get('post_video_avg_time_watched') or 0) / 1000,
        'arranque': primeras(segs), 'rasgos': rasgos(primeras(segs)),
        'final': segs[-1][2], 'frases': frases,
        'mes': r['created_time'][:7], 'grupo': 'reciente' if r['created_time'] >= '2026-09-25' else 'antes',
    })

json.dump(filas, open(M / 'retencion_texto.json', 'w'), ensure_ascii=False, indent=1)
print('reels con texto y curva:', len(filas))
med = lambda xs: st.median(xs) if xs else float('nan')
pct = lambda xs, f: 100 * sum(map(f, xs)) / len(xs) if xs else float('nan')

print('\n== Arranque (primeros 4 s) vs retención y plays ==')
print(f"{'rasgo':18}{'n':>4}{'r3 con':>8}{'r3 sin':>8}{'plays con':>11}{'plays sin':>11}{'%>100K':>8}")
for k in RASGOS:
    c = [f for f in filas if f['rasgos'][k]]
    s = [f for f in filas if not f['rasgos'][k]]
    print(f"{k:18}{len(c):>4}{med([f['r3'] for f in c]):8.2f}{med([f['r3'] for f in s]):8.2f}"
          f"{med([f['plays'] for f in c]):11.0f}{med([f['plays'] for f in s]):11.0f}{pct(c, lambda f: f['plays'] > 100000):8.1f}")

print('\n== Retención en segundo 3 vs alcance ==')
for lo, hi in [(0, .7), (.7, .8), (.8, .9), (.9, .95), (.95, 2)]:
    g = [f for f in filas if lo <= f['r3'] < hi]
    print(f"r3 {lo:.2f}-{hi:.2f}: n={len(g):3} plays mediana={med([f['plays'] for f in g]):9.0f} %>100K={pct(g, lambda f: f['plays'] > 100000):5.1f}")

print('\n== Duración ==')
for lo, hi in [(0, 30), (30, 60), (60, 90), (90, 150), (150, 240), (240, 9999)]:
    g = [f for f in filas if lo <= f['dur'] < hi]
    print(f"{lo:>4}-{hi:<5}s n={len(g):3} plays={med([f['plays'] for f in g]):8.0f} r3={med([f['r3'] for f in g]):.2f} "
          f"r10={med([f['r10'] for f in g]):.2f} final={med([f['rfin'] for f in g]):.2f} prom_visto={med([f['avg_s'] for f in g]):5.1f}s "
          f"%>100K={pct(g, lambda f: f['plays'] > 100000):5.1f}")

print('\n== Curva típica (mediana) ==')
for k in ['r1', 'r3', 'r5', 'r10', 'r30', 'r60']:
    print(k, round(med([f[k] for f in filas]), 3))

print('\n== Final: ¿termina en frase completa? ==')
for nombre, cond in [('termina con . ? !', lambda f: bool(re.search(r'[.?!]\s*$', f['final']))),
                     ('termina cortado', lambda f: not re.search(r'[.?!]\s*$', f['final']))]:
    g = [f for f in filas if cond(f)]
    print(f"{nombre:20} n={len(g):3} plays={med([f['plays'] for f in g]):8.0f} replays/plays={med([f['replays'] / max(f['plays'], 1) for f in g]):.3f}")

todas = [x | {'titulo': f['titulo']} for f in filas for x in f['frases'] if f['plays'] > 5000]
todas.sort(key=lambda x: x['caida_s'])
print('\n== Frases donde MENOS se va la gente (o regresan) ==')
for x in todas[:25]:
    print(f"{x['caida_s'] * 100:6.2f}%/s  {x['ini']:5.0f}s  {x['txt'][:70]}  [{x['titulo'][:35]}]")
print('\n== Frases donde MÁS se va la gente ==')
for x in todas[-25:]:
    print(f"{x['caida_s'] * 100:6.2f}%/s  {x['ini']:5.0f}s  {x['txt'][:70]}  [{x['titulo'][:35]}]")

print('\n== Arranques de los 15 con mejor r3 (plays>5K) ==')
for f in sorted([f for f in filas if f['plays'] > 5000], key=lambda f: -f['r3'])[:15]:
    print(f"r3={f['r3']:.2f} plays={f['plays']:>8} {f['dur']:5.0f}s | {f['titulo'][:40]} | {f['arranque'][:90]}")
print('\n== Arranques de los 15 con peor r3 (plays>5K) ==')
for f in sorted([f for f in filas if f['plays'] > 5000], key=lambda f: f['r3'])[:15]:
    print(f"r3={f['r3']:.2f} plays={f['plays']:>8} {f['dur']:5.0f}s | {f['titulo'][:40]} | {f['arranque'][:90]}")
