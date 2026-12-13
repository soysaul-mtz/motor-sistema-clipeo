"""Baja los subtítulos automáticos en español (solo texto) de los episodios con ficha .info.json y los pasa a texto con tiempos."""
import json, glob, time, urllib.request
from pathlib import Path
UA = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15', 'Accept-Language': 'es-MX,es;q=0.9'}
for f in sorted(glob.glob('*.info.json')):
    d = json.load(open(f)); vid = d['id']; sal = Path(vid + '.txt')
    if sal.exists() and sal.stat().st_size > 5000:
        print(vid, 'ya estaba'); continue
    caps = d.get('automatic_captions', {})
    lista = caps.get('es-orig') or caps.get('es') or []
    u = next((c['url'] for c in lista if c.get('ext') == 'json3'), None)
    if not u:
        print(vid, 'SIN subtítulos'); continue
    ok = False
    for intento in range(4):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
            ok = True; break
        except Exception as e:
            print(vid, 'reintento', intento, str(e)[:60], flush=True); time.sleep(20 * (intento + 1))
    if not ok:
        print(vid, 'FALLÓ'); continue
    ev = json.loads(b).get('events', [])
    lin = []
    for e in ev:
        t = ''.join(s.get('utf8', '') for s in e.get('segs', []) or []).replace('\n', ' ').strip()
        if t: lin.append((e.get('tStartMs', 0) / 1000, t))
    sal.write_text('\n'.join(f"{int(a // 60):03d}:{int(a % 60):02d} {t}" for a, t in lin))
    print(vid, 'ok', len(lin), 'líneas', sum(len(t.split()) for _, t in lin), 'palabras', flush=True)
    time.sleep(4)
