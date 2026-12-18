"""Censura palabras en un video ya renderizado: silencia el audio en cada intervalo y pixela la boca de quien habla.
uso: python censurar.py <entrada.mp4> <salida.mp4> [--prueba carpeta]   (intervalos en INTERVALOS)"""
import sys, json, subprocess, statistics, pathlib
PERSONAS = pathlib.Path(__file__).parent / "bin/personas"
INTERVALOS = [(3.72, 4.92), (93.00, 94.16), (106.54, 107.12), (280.68, 281.48)]
W, H = 1080, 1350
ent, sal = sys.argv[1], sys.argv[2]
cajas = []
for a, b in INTERVALOS:
    r = subprocess.run([str(PERSONAS), ent, f"{a - 0.1:.2f}", f"{b + 0.1:.2f}", "8"], capture_output=True, text=True)
    cs = [max(m["c"], key=lambda c: c[2]) for m in json.loads(r.stdout or "[]") if m.get("c")]
    assert cs, ("sin cara", a, b)
    cx, cy, w, h = (statistics.median(c[k] for c in cs) for k in range(4))
    dx = max(c[0] for c in cs) - min(c[0] for c in cs); dy = max(c[1] for c in cs) - min(c[1] for c in cs)
    bw = int((0.66 * w + dx) * W) // 2 * 2; bh = int((0.40 * h + dy) * H) // 2 * 2
    x = int(cx * W - bw / 2); y = int((cy + 0.27 * h) * H - bh / 2)
    cajas.append((x, y, bw, bh)); print(f"{a:.2f}-{b:.2f}  cara cx={cx:.3f} cy={cy:.3f} w={w:.3f} h={h:.3f}  boca {x},{y} {bw}x{bh}  mov {dx:.3f},{dy:.3f}", flush=True)
n = len(INTERVALOS); BLO = 9          # cuadros a lo ancho de la boca
f = f"[0:v]split={n + 1}[base]" + "".join(f"[s{i}]" for i in range(n)) + ";"
ult = "base"
for i, ((a, b), (x, y, bw, bh)) in enumerate(zip(INTERVALOS, cajas)):
    f += f"[s{i}]crop={bw}:{bh}:{x}:{y},scale={BLO}:{max(int(BLO * bh / bw), 3)}:flags=area,scale={bw}:{bh}:flags=neighbor[p{i}];"
    f += f"[{ult}][p{i}]overlay={x}:{y}:enable='between(t,{a},{b})'[o{i}];"; ult = f"o{i}"
f += f"[{ult}]format=yuv420p[v];[0:a]" + ",".join(f"volume=0:enable='between(t,{a},{b})'" for a, b in INTERVALOS) + "[a]"
subprocess.run(["nice", "-n", "15", "ffmpeg", "-y", "-loglevel", "error", "-i", ent, "-filter_complex", f, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sal], check=True)
print("LISTO", sal)
