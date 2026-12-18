"""Ubica en el podcast los clips ya publicados: transcribe el inicio y el final de cada uno y los busca en la transcripción.
uso: python usados.py <carpeta_trans> <carpeta_clips>   → usados.json"""
import sys, json, subprocess, tempfile, pathlib
import mlx_whisper, util
ws = util.cargar(sys.argv[1]); N = [util.norm(w["w"]) for w in ws]
idx = {}
for i in range(len(N) - 3):
    idx.setdefault(" ".join(N[i:i + 4]), []).append(i)
def ubicar(palabras):
    """(tiempo del podcast donde cae la primera palabra del pedazo) por voto de 4-gramas."""
    q = [util.norm(w["word"].strip()) for w in palabras]; votos = {}
    for k in range(len(q) - 3):
        for i in idx.get(" ".join(q[k:k + 4]), []):
            d = round(ws[i]["s"] - palabras[k]["start"]); votos[d] = votos.get(d, 0) + 1
    if not votos: return None, 0
    d = max(votos, key=votos.get); return d, votos[d] + votos.get(d - 1, 0) + votos.get(d + 1, 0)
out = []
for f in sorted(pathlib.Path(sys.argv[2]).glob("*.mp4")):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
    r = {"id": f.stem, "dur": round(dur, 1)}
    for nombre, t0 in (("ini", 0), ("fin", max(dur - 40, 0))):
        with tempfile.TemporaryDirectory() as tmp:
            mp3 = pathlib.Path(tmp) / "a.mp3"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-t", "36", "-i", str(f), "-vn", "-ac", "1", "-ar", "16000", str(mp3)], check=True)
            t = mlx_whisper.transcribe(str(mp3), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="es", word_timestamps=True, condition_on_previous_text=False)
        pal = [w for s in t["segments"] for w in s["words"] if w["word"].strip()]
        d, v = ubicar(pal)
        r[nombre] = None if d is None else d - t0      # desfase: tiempo_podcast = tiempo_clip + desfase
        r[nombre + "_votos"] = v
    out.append(r); print(r, flush=True)
json.dump(out, open(pathlib.Path(sys.argv[1]) / "usados.json", "w"), indent=1)
