"""Comprueba que la instalación quedó completa: datos, programas y librerías. No toca Facebook ni renderiza nada.
uso: .venv/bin/python verificar.py"""
import json, shutil, sys, importlib
from pathlib import Path
RAIZ = Path(__file__).parent; R = RAIZ / "contenido-corto-facebook"; L = RAIZ / "contenido-largo-youtube"; mal = []
def linea(ok, texto):
    print(("  bien  " if ok else "  FALTA ") + texto)
    if not ok: mal.append(texto)

print("Datos")
for arch, nombre in [("meta/js_todo_norm.json", "Jorge Serratos"), ("meta/todo_norm.json", "Sinergéticos")]:
    f = R / arch
    if not f.exists():
        linea(False, f"{arch} (corre: python3 descomprimir.py)"); continue
    V = json.load(open(f)); fechas = sorted(v["fecha"] for v in V)
    linea(len(V) > 10000, f"{nombre}: {len(V):,} videos del {fechas[0]} al {fechas[-1]}")
G = json.load(open(R / "meta/ganancias_3_anos.json"))
for k, s in G.items():
    linea(len(s) > 1000, f"ganancias diarias de {k}: {len(s)} días, hasta {max(s)}")
linea(len(list((R / "meta/reels").glob("*/audio.json"))) > 500, "transcripciones de reels con retención (meta/reels)")
linea(len(list((R / "ganchos").glob("*/texto.json"))) >= 120, "120 ganchos transcritos (ganchos)")
linea(len(list((R / "youtube").glob("*.txt"))) >= 20, "transcripciones de 20 podcasts (youtube)")
linea(len(list((R / "informes").glob("INFORME-*.md"))) == 8, "8 informes")

print("Datos de YouTube (contenido largo)")
for canal in sorted((L / "datos").glob("*")) if (L / "datos").exists() else []:
    f = canal / "videos.json"
    if not f.exists():
        linea(False, f"{f.relative_to(RAIZ)} (corre: python3 descomprimir.py)"); continue
    V = json.load(open(f)); nombre = json.load(open(canal / "canal.json"))["titulo"]
    linea(len(V) > 1000, f"{nombre}: {len(V):,} videos públicos")
    for arch, texto in [("metricas.json", "métricas por video"), ("retencion.json", "curvas de retención"),
                        ("retencion_org.json", "curvas de retención del público orgánico"), ("intros.json", "medición de intros")]:
        g = canal / arch
        linea(g.exists() and len(json.load(open(g))) > 300, f"{texto} ({arch})")
    linea(len(list((canal / "transcripciones").glob("*.txt"))) > 300, "transcripciones de los podcasts")

print("Programas")
for p in ("ffmpeg", "ffprobe", "yt-dlp"):
    linea(shutil.which(p) is not None, p)
linea((R / "clipper/bin/personas").exists(), "clipper/bin/personas (detector de personas; solo Mac)")

print("Librerías de Python")
for m in ("PIL", "numpy", "requests", "openpyxl", "cv2"):
    try: importlib.import_module(m); linea(True, m)
    except Exception: linea(False, m)
try: importlib.import_module("mlx_whisper"); linea(True, "mlx_whisper (transcripción; solo Mac con chip Apple)")
except Exception: linea(False, "mlx_whisper (transcripción; solo Mac con chip Apple)")
sys.path.insert(0, str(R / "clipper"))
try:
    import render, ligero, util
    ws = util.cargar(R / "clipper/562"); linea(len(ws) > 5000, f"motor de clipeo carga y lee el episodio de ejemplo ({len(ws):,} palabras)")
except Exception as e:
    linea(False, f"motor de clipeo: {str(e)[:120]}")

print("\nTODO BIEN" if not mal else f"\nFALTAN {len(mal)} COSAS (ver arriba)")
sys.exit(1 if mal else 0)
