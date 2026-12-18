"""Tanda 1 del podcast #555 (José Carlos González-Hurtado): 7 clips largos y 5 reels. Uno a la vez, prioridad baja. Reanudable."""
import os, json, time, pathlib, util, render
V = os.path.expanduser("~/Downloads/Podcast José Carlos González/Podcast 555 - Dios es real - José Carlos González-Hurtado.mp4")
OUT = pathlib.Path(os.path.expanduser("~/Downloads/Podcast José Carlos González/Clips y reels"))
ws = util.cargar("555")

def t_ini(frase, cerca):
    if frase is None: return cerca          # inicio puesto a mano (segundo exacto)
    i = util.buscar(ws, frase, cerca)[0]; assert abs(ws[i]["s"] - cerca) < 12, (frase, ws[i]["s"])
    return round(ws[i]["s"] - 0.10, 2)
def t_fin(frase, cerca):
    i = util.buscar(ws, frase, cerca)[0]; j = i + len(util.norm(frase).split()) - 1; assert abs(ws[j]["e"] - cerca) < 12, (frase, ws[j]["e"])
    sig = ws[j + 1]["s"] if j + 1 < len(ws) else ws[j]["e"] + 1
    return round(min(ws[j]["e"] + 0.45, sig - 0.05), 2)

T = [
 ("CLIP 1", "clip", "¿Estamos viviendo el fin de los tiempos?", "fin de los tiempos?", [("Estamos viviendo señales", 5122, "tienen dificultades", 5469)]),
 ("CLIP 2", "clip", "La prueba más grande de que Jesús es Dios", "Jesús es Dios", [("Cuál dirías que es la evidencia", 3789, "necesariamente sí es así", 4138)]),
 ("CLIP 3", "clip", "La ciencia ya demostró que Dios existe", "Dios existe", [("Cuál consideras que es la evidencia", 681, "es lo que llamamos Dios", 925), ("regresemos al matemático", 1812, "Eso es lo que llamamos Dios", 1982)]),
 ("CLIP 4", "clip", "Si no perdonas no puedes ser feliz", "no puedes ser feliz", [("si tú no perdonas", 5531, "Él sigue insistiendo", 5914)]),
 ("CLIP 5", "clip", "Le pedí 3 cosas a Dios y no me escuchó", "no me escuchó", [("mi historia en un resumen", 7148, "eso es providencial", 7503)]),
 ("CLIP 6", "clip", "Sus enemigos confirmaron los milagros de Jesús", "los milagros de Jesús", [("si yo llego a decir dentro de dos años", 4903, "tiene el testimonio Flaviano", 5120)]),
 ("REEL 1", "reel", "Si eres padre, esta es tu única tarea", None, [("qué es lo que tenemos que hacer los padres", 1086, "en el centro de tu familia", 1165)]),
 ("REEL 2", "reel", "Lo que a los curas no les gusta decirte", None, [("Esto es algo que a los curas", 6317, "nada menos que de Dios", 6374)]),
 ("REEL 3", "reel", "¿Por qué la luz viaja a 300 mil km por segundo?", None, [("Cuál es la velocidad de la luz", 2349, "no tener que creer en Dios", 2447)]),
 ("REEL 4", "reel", "Lo que ninguna otra religión te promete", None, [("Jesucristo se encarnó para salvarte", 3063, "Yo soy el cartero", 3102)]),
 ("REEL 5", "reel", "La pregunta de la que depende tu alma", None, [("no hay ninguna razón para no creer", 6938, "Llámale por su nombre", 7040)]),
 ("REEL 6", "reel", "Quiero creer en Dios y no puedo", None, [(None, 3326.60, "de quien no puede mentir", 3437)]),
]
# palabras mal transcritas (mismo número de palabras; ∅ = no mostrar)
ARREGLOS = {
 "REEL 2": [("no significa de Dios no te quiera", "no significa que Dios no te quiera")],
 "REEL 3": [("300 000 kilómetros", "300 mil kilómetros"), ("es 0 120 0 120 y luego 139", "es cero coma 120 ceros y luego 139")],
 "REEL 5": [("En Lausen", "∅ ∅")],
 "REEL 6": [("me he invitado", "me ha invitado"), ("pues quírela", "pues quiérela"), ("hacer un discurso", "hacer un excursus"), ("29 13", "29:13 ∅")],
}
def corregidas(cod, tr):
    out = [dict(w) for w in ws]
    for frase, nueva in ARREGLOS.get(cod, []):
        hits = [i for i in util.buscar(out, frase) if any(a - 2 <= out[i]["s"] <= b for a, b in tr)]
        assert hits, (cod, frase)
        for k, n in enumerate(nueva.split()):
            out[hits[0] + k]["w"] = "" if n == "∅" else n
    return out
reg = pathlib.Path("555/tanda1.json"); hechos = json.loads(reg.read_text()) if reg.exists() else {}
for cod, fmt, titulo, rojo, tramos in T:
    tr = [(t_ini(a, ca), t_fin(b, cb)) for a, ca, b, cb in tramos]
    nombre = f"{cod} - {titulo.replace('¿', '').replace('?', '').replace(',', '')}.mp4"
    if cod in hechos and (OUT / nombre).exists():
        continue
    t0 = time.time()
    r = render.hacer(V, corregidas(cod, tr), tr, titulo, fmt, OUT / nombre, rojo=rojo)
    r.update(cod=cod, formato=fmt, titulo=titulo, tramos=tr, archivo=nombre, seg_render=round(time.time() - t0))
    hechos[cod] = r; reg.write_text(json.dumps(hechos, ensure_ascii=False, indent=1))
    print(cod, r["dur"], "s", "| pedazos", r["pedazos"], "| tomas", r["tomas"], "| render", r["seg_render"], "s", flush=True)
print("TANDA LISTA", flush=True)
