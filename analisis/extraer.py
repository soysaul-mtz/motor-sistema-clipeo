"""Saca los primeros 15 s (audio + 3 cuadros) de una muestra: los que más ganaron y algunos que no ganaron."""
import json, random, subprocess, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cruzar import clave
AQUI = Path(__file__).parent
OUT = AQUI.parent/'ganchos'
cruce = [r for r in json.load(open(AQUI/'cruce.json')) if 'ing' in r]

uno = {}
for r in sorted(cruce, key=lambda r: (-r['aprobado'], Path(r['archivo']).stat().st_size)):
    uno.setdefault(clave(r['titulo']), r)
todos = sorted(uno.values(), key=lambda r: -r['ing'])
top = todos[:80]
random.seed(7)
bajos = random.sample([r for r in todos if r['ing'] < 3], 40)
muestra = [dict(r, grupo='top') for r in top] + [dict(r, grupo='bajo') for r in bajos]
json.dump(muestra, open(AQUI/'muestra.json', 'w'), ensure_ascii=False, indent=1)

for i, r in enumerate(muestra):
    d = OUT/f"{i:03d}"
    if (d/'f8.jpg').exists(): continue
    d.mkdir(parents=True, exist_ok=True)
    src = r['archivo']
    tmp = d/'g.mp4'
    try:
        subprocess.run(['nice', '-n', '15', 'ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-t', '16', '-i', src, '-c', 'copy', str(tmp)], check=True, timeout=600)
        subprocess.run(['nice', '-n', '15', 'ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', str(tmp), '-vn', '-ac', '1', '-ar', '16000', '-t', '15', str(d/'audio.wav')], check=True)
        for t in (0.5, 3, 8):
            subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(t), '-i', str(tmp), '-frames:v', '1', '-vf', 'scale=480:-2', str(d/f"f{int(t)}.jpg")], check=True)
        info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', str(tmp)], capture_output=True, text=True).stdout.strip()
        json.dump(dict(r, resolucion=info), open(d/'info.json', 'w'), ensure_ascii=False, indent=1)
    except Exception as e:
        print('FALLÓ', i, src, e, flush=True)
    finally:
        tmp.unlink(missing_ok=True)
    print(f"{i+1}/{len(muestra)} {r['grupo']} ${r['ing']:.0f} {r['titulo'][:50]}", flush=True)
print('EXTRACCION LISTA', flush=True)
