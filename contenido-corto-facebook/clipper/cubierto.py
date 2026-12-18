"""Qué segundos exactos del podcast cubre cada clip ya publicado (sirve para clips armados con varios tramos).
uso: python cubierto.py <carpeta_trans> <clip.mp4> ...   → imprime rangos del podcast por clip"""
import sys, json, subprocess, tempfile, pathlib
import mlx_whisper, util
ws = util.cargar(sys.argv[1]); N = [util.norm(w["w"]) for w in ws]
idx = {}
for i in range(len(N) - 3): idx.setdefault(" ".join(N[i:i + 4]), []).append(i)
res = {}
for f in sys.argv[2:]:
    with tempfile.TemporaryDirectory() as tmp:
        mp3 = pathlib.Path(tmp) / "a.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", str(mp3)], check=True)
        t = mlx_whisper.transcribe(str(mp3), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="es", word_timestamps=True, condition_on_previous_text=False)
    pal = [w for s in t["segments"] for w in s["words"] if w["word"].strip()]
    q = [util.norm(w["word"].strip()) for w in pal]; pts = []
    for k in range(len(q) - 3):
        hits = idx.get(" ".join(q[k:k + 4]), [])
        if len(hits) == 1: pts.append((pal[k]["start"], ws[hits[0]]["s"]))
    rangos = []                                   # agrupar por desfase constante
    for tc, tp in pts:
        d = tp - tc
        if rangos and abs(rangos[-1][2] - d) < 2.5: rangos[-1][1] = tp
        else: rangos.append([tp, tp, d])
    rangos = [(round(a), round(b) + 2) for a, b, d in rangos if b - a > 3]
    res[pathlib.Path(f).stem] = rangos; print(pathlib.Path(f).stem, rangos, flush=True)
json.dump(res, open(pathlib.Path(sys.argv[1]) / "cubierto.json", "w"), indent=1)
