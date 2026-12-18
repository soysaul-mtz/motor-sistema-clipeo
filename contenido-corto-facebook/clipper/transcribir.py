"""Transcribe un podcast con tiempo por palabra, local (mlx-whisper). Pedazos de 10 min, reanudable.
uso: python transcribir.py <video> <carpeta_salida>"""
import sys, json, subprocess, tempfile, pathlib, unicodedata
video, out = sys.argv[1], pathlib.Path(sys.argv[2]); (out / "trans").mkdir(parents=True, exist_ok=True)
CHUNK = 600
MALAS = ("suscribete al canal", "amara.org", "gracias por ver", "subtitulos realizados", "no olvides suscribirte")
def mala(t):
    n = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    return any(f in n for f in MALAS)
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video], capture_output=True, text=True).stdout)
import mlx_whisper
t0 = 0.0
while t0 < total - 1:
    f = out / "trans" / f"{int(t0):06d}.json"
    if not f.exists():
        dur = min(CHUNK, total - t0)
        with tempfile.TemporaryDirectory() as tmp:
            mp3 = pathlib.Path(tmp) / "a.mp3"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", video, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k", str(mp3)], check=True)
            r = mlx_whisper.transcribe(str(mp3), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="es", word_timestamps=True,
                                       condition_on_previous_text=False, compression_ratio_threshold=2.2, no_speech_threshold=0.5, logprob_threshold=-0.8)
        ws = [{"w": w["word"].strip(), "s": round(w["start"] + t0, 3), "e": round(w["end"] + t0, 3)}
              for sg in r["segments"] if not mala(sg.get("text", "")) for w in sg["words"] if w["word"].strip()]
        f.write_text(json.dumps(ws, ensure_ascii=False))
        print(f"transcrito {int(t0)//60}-{int(t0+dur)//60} min ({len(ws)} palabras)", flush=True)
    t0 += CHUNK
todo = []
for f in sorted((out / "trans").glob("*.json")): todo += json.loads(f.read_text())
(out / "trans.json").write_text(json.dumps({"duracion": total, "words": todo}, ensure_ascii=False))
print("LISTO", len(todo), "palabras", flush=True)
