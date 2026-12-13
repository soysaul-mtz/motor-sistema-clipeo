"""Deja cada video de una carpeta en -14 LUFS (sube o baja el audio sin tocar la imagen). uso: python nivelar.py <carpeta>"""
import sys, re, subprocess, pathlib
for f in sorted(pathlib.Path(sys.argv[1]).glob("*.mp4")):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = float(re.findall(r"I:\s+(-?[0-9.]+) LUFS", e)[-1]); g = -14 - i
    if abs(g) < 0.4: print(f.name[:40], i, "ok"); continue
    tmp = f.with_name("_tmp_" + f.name)
    r = subprocess.run(["nice", "-n", "15", "ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-c:v", "copy", "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:level=false", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)], capture_output=True, text=True)
    if r.returncode: print(f.name, "FALLÓ", r.stderr[-200:]); tmp.unlink(missing_ok=True); continue
    tmp.replace(f); print(f.name[:40], i, "→ ajustado", round(g, 2), "dB", flush=True)
