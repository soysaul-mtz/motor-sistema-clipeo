"""Busca en un tramo del episodio el letrero de «Suscrito» (pastilla blanca abajo al centro) que YouTube trae quemado en el video original.
uso: python letreros.py <video> <ini> <fin>   → imprime [(ini, fin), ...] en segundos de la grabación
Los rangos se anotan en <episodio>/ajustes.json como "letreros": [[ini, fin, fraccion], ...] (fraccion = cuánto de arriba se conserva, 0.80 si no se pone);
ligero.hacer acerca la imagen en esos pedazos para dejarlo fuera.
OJO: solo detecta la pastilla de «Suscrito». El letrero rojo «Únete al canal» (más alto, pide 0.76) no lo detecta: hay que mirar la franja de abajo
de cada tramo (ffmpeg fps=0.5,crop=1920:300:0:780,tile) antes de entregar."""
import re, sys, subprocess
def buscar(video, a, b, x=835, y=918, w=180, h=50):
    """(x, y, w, h) = zona de la pastilla en 1920x1080. Devuelve los ratos donde está encendida, con medio segundo de margen por la entrada y salida."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", str(video), "-an", "-vf",
                        f"fps=4,crop={w}:{h}:{x}:{y},signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"], capture_output=True, text=True).stdout
    ts = [float(v) for v in re.findall(r"pts_time:([0-9.]+)", r)]; ys = [float(v) for v in re.findall(r"YAVG=([0-9.]+)", r)]
    out = []
    for t, v in zip(ts, ys):
        if v > 150:
            if out and a + t - out[-1][1] < 1.0: out[-1][1] = a + t
            else: out.append([a + t, a + t])
    return [(round(p - 1.2, 1), round(q + 1.4, 1)) for p, q in out]
if __name__ == "__main__":
    print(buscar(sys.argv[1], float(sys.argv[2]), float(sys.argv[3])))
