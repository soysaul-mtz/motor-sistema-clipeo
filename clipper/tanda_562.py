"""Tanda del podcast #562 (Yokoi Kenji): todos los clips y reels que tienen sentido. Uno a la vez, prioridad baja. Reanudable.
uso: python tanda_562.py [COD ...]      (sin argumentos hace todos los que falten; con códigos rehace solo esos)
La lista de cortes vive en 562/cortes.json:
  [{"cod","formato","titulo","rojo","tramos":[[frase_ini|null, seg_cerca, frase_fin, seg_cerca], ...], "arreglos":[[frase, nueva], ...]}]
Los tramos se pegan en el orden dado (el primero puede ser el arranque fuerte)."""
import sys, json, time, pathlib, util, render
V = "/Volumes/SANDISK K/Podcast /jokoi kenji/Podcast completo/Podcast 562 - Yokoi Kenji.mp4"
OUT = pathlib.Path("/Volumes/SANDISK K/Podcast /jokoi kenji")
AQUI = pathlib.Path(__file__).parent
ws = util.cargar(AQUI / "562")
TOPE_DER = json.loads((AQUI / "562/ajustes.json").read_text()).get("tope_der") if (AQUI / "562/ajustes.json").exists() else None

def t_ini(frase, cerca):
    if frase is None: return cerca          # inicio puesto a mano (segundo exacto)
    h = util.buscar(ws, frase, cerca); assert h, ("no encontré", frase)
    i = h[0]; assert abs(ws[i]["s"] - cerca) < 15, (frase, ws[i]["s"])
    return round(ws[i]["s"] - 0.10, 2)
def t_fin(frase, cerca):
    if frase is None: return cerca
    h = util.buscar(ws, frase, cerca); assert h, ("no encontré", frase)
    i = h[0]; j = i + len(util.norm(frase).split()) - 1; assert abs(ws[j]["e"] - cerca) < 15, (frase, ws[j]["e"])
    sig = ws[j + 1]["s"] if j + 1 < len(ws) else ws[j]["e"] + 1
    return round(min(ws[j]["e"] + 0.45, sig - 0.05), 2)

def corregidas(c, tr):
    out = [dict(w) for w in ws]
    for frase, nueva in c.get("arreglos", []):
        hits = [i for i in util.buscar(out, frase) if any(a - 2 <= out[i]["s"] <= b for a, b in tr)]
        assert hits, (c["cod"], frase)
        for h in hits:
            for k, n in enumerate(nueva.split()):
                out[h + k]["w"] = "" if n == "∅" else n.replace("_", " ")
    return out

def nombre(c):
    t = c["titulo"]
    for ch in "¿?¡!,:\"/\\*<>|": t = t.replace(ch, "")
    return f"{c['cod']} - {t}.mp4"

if __name__ == "__main__":
    T = json.loads((AQUI / "562/cortes.json").read_text())
    solo = set(sys.argv[1:])
    reg = AQUI / "562/tanda.json"; hechos = json.loads(reg.read_text()) if reg.exists() else {}
    for c in T:
        cod = c["cod"]
        if solo and cod not in solo: continue
        tr = [(t_ini(a, ca), t_fin(b, cb)) for a, ca, b, cb in c["tramos"]]
        sal = OUT / nombre(c)
        if not solo and cod in hechos and sal.exists() and hechos[cod].get("tramos") == [list(x) for x in tr] and hechos[cod].get("titulo") == c["titulo"]:
            continue
        t0 = time.time()
        try:
            r = render.hacer(V, corregidas(c, tr), tr, c["titulo"], c["formato"], sal, rojo=c.get("rojo"), tope_der=TOPE_DER)
        except Exception as e:
            print(cod, "FALLÓ:", str(e)[-400:], flush=True); continue
        r.update(cod=cod, formato=c["formato"], titulo=c["titulo"], tramos=tr, archivo=sal.name, seg_render=round(time.time() - t0))
        hechos[cod] = r; reg.write_text(json.dumps(hechos, ensure_ascii=False, indent=1))
        print(cod, r["dur"], "s", "| pedazos", r["pedazos"], "| tomas", r["tomas"], "| saltos", r["saltos_sin_corte"], "| render", r["seg_render"], "s", flush=True)
    print("TANDA LISTA", flush=True)
