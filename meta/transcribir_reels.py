"""Para cada reel de podcast: baja el video, saca audio, transcribe con tiempos (whisper.cpp turbo) y borra el video."""
import os, json, subprocess, urllib.request
from pathlib import Path
AQUI = Path(__file__).parent
OUT = AQUI/'reels'; OUT.mkdir(exist_ok=True)
MODELO = Path.home()/'.cache/whisper-cpp/ggml-large-v3-turbo.bin'
PT = subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', 'meta-page-token-sinergeticos', '-w'], capture_output=True, text=True).stdout.strip()
import sys
if '--recientes' in sys.argv:  # formato actual (clips con headline desde fin de sep 2026)
    v = [x | {'plays': x.get('blue_reels_play_count') or 0} for x in json.load(open(AQUI/'historial_reels.json'))
         if x.get('created_time', '') >= '2026-09-25' and (x.get('length') or 0) > 5]
else:
    v = [x for x in json.load(open(AQUI/'sinergeticos_enriquecido.json')) if x['tipo'] == 'podcast']
v.sort(key=lambda x: -x['plays'])
for i, x in enumerate(v):
    d = OUT/x['id']
    if (d/'audio.json').exists(): continue
    d.mkdir(exist_ok=True)
    mp4, wav = d/'v.mp4', d/'audio.wav'
    try:
        src = json.load(urllib.request.urlopen(f"https://graph.facebook.com/v25.0/{x['id']}?fields=source&access_token={PT}", timeout=60))['source']
        urllib.request.urlretrieve(src, mp4)
        subprocess.run(['nice', '-n', '15', 'ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', str(mp4), '-vn', '-ac', '1', '-ar', '16000', str(wav)], check=True)
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', '0.5', '-i', str(mp4), '-frames:v', '1', '-vf', 'scale=360:-2', str(d/'f0.jpg')])
        mp4.unlink()
        subprocess.run(['nice', '-n', '15', 'whisper-cli', '-m', str(MODELO), '-l', 'es', '-oj', '-ml', '60', '-sow', '-of', str(d/'audio'), str(wav)], check=True, capture_output=True)
        wav.unlink()
        print(f"{i+1}/{len(v)} {x['plays']:>9} {(x.get('description') or '')[:50]!r}", flush=True)
    except Exception as e:
        print('FALLÓ', i, x['id'], e, flush=True)
        mp4.unlink(missing_ok=True)
print('TRANSCRIPCION REELS LISTA', flush=True)
