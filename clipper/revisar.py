"""Control de calidad de una tanda: tamaño, duración, volumen, silencio al arranque y hoja de 8 fotogramas por video.
uso: python revisar.py <carpeta_de_clips> <carpeta_hojas>"""
import sys, re, subprocess, pathlib
C, Hj = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); Hj.mkdir(parents=True, exist_ok=True)
def sh(c): return subprocess.run(c, capture_output=True, text=True)
for f in sorted(C.glob("*.mp4")):
    p = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration,size", "-of", "csv=p=0", str(f)]).stdout.split()
    w, h, fps = p[0].split(",")[:3]; dur, size = (float(x) for x in p[1].split(","))
    e = sh(["ffmpeg", "-hide_banner", "-i", str(f), "-vn", "-af", "ebur128", "-f", "null", "-"]).stderr
    lufs = re.findall(r"I:\s+(-?[0-9.]+) LUFS", e)[-1]
    s = sh(["ffmpeg", "-hide_banner", "-t", "3", "-i", str(f), "-vn", "-af", "silencedetect=noise=-35dB:d=0.1", "-f", "null", "-"]).stderr
    ini = re.search(r"silence_start: 0(?:\.0+)?\n.*?silence_end: ([0-9.]+)", s, re.S)
    arranque = float(ini.group(1)) if ini else 0.0
    ts = [0.5, 3, 8, dur * 0.2, dur * 0.4, dur * 0.6, dur * 0.8, dur - 5.5]
    for k, t in enumerate(ts):
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(f), "-frames:v", "1", "-vf", "scale=-1:540", str(Hj / f"_{k}.jpg")])
    sh(["ffmpeg", "-v", "error", "-y", "-i", str(Hj / "_%d.jpg"), "-vf", "tile=8x1", "-frames:v", "1", str(Hj / (f.stem[:6].strip() + ".jpg"))])
    avisos = [a for a, c in (("no es 1080x1350", (w, h) != ("1080", "1350")), ("volumen fuera", abs(float(lufs) + 14) > 1.5), ("arranca tarde", arranque > 0.3)) if c]
    print(f"{f.name[:58]:58} {int(dur)//60}:{int(dur)%60:02d}  {size/1e6:6.1f} MB  {lufs} LUFS  voz a {arranque:.2f}s  {'AVISO: ' + ', '.join(avisos) if avisos else 'ok'}", flush=True)
for k in range(8): (Hj / f"_{k}.jpg").unlink(missing_ok=True)
