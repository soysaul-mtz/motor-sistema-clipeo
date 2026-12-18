"""Rehace un video de la tanda con ARRANQUE FUERTE: primero las frases más polémicas (10–20 s), luego el clip como estaba.
uso: python gancho.py "CLIP 6" 4947.4-4955.3 5001.2-5006.3   (tramos del gancho en segundos del podcast, en el orden en que van)"""
import sys, json, os, pathlib, time, util, render
V = os.path.expanduser("~/Downloads/Podcast José Carlos González/Podcast 555 - Dios es real - José Carlos González-Hurtado.mp4")
OUT = pathlib.Path(os.path.expanduser("~/Downloads/Podcast José Carlos González/Clips y reels/Prueba arranque fuerte"))
reg = json.loads(pathlib.Path("555/tanda1.json").read_text()); cod = sys.argv[1]; v = reg[cod]
gancho = [tuple(float(x) for x in a.split("-")) for a in sys.argv[2:]]
tramos = gancho + [tuple(t) for t in v["tramos"]]
rojo = {"CLIP 1": "fin de los tiempos?", "CLIP 2": "Jesús es Dios", "CLIP 3": "Dios existe", "CLIP 4": "no puedes ser feliz", "CLIP 5": "no me escuchó", "CLIP 6": "los milagros de Jesús"}.get(cod)
t0 = time.time(); sal = OUT / v["archivo"].replace(cod + " - ", cod + " ARRANQUE FUERTE - ")
r = render.hacer(V, util.cargar("555"), tramos, v["titulo"], v["formato"], sal, rojo=rojo)
print(cod, "listo:", sal, "|", r["dur"], "s | pedazos", r["pedazos"], "| render", round(time.time() - t0), "s")
