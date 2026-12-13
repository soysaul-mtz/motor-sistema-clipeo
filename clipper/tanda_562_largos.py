"""Versiones largas del #562 (Yokoi Kenji) en formato ligero (ver ligero.py). Uno a la vez, prioridad baja. Reanudable.
uso: python tanda_562_largos.py [--ver] [--prueba N] [COD ...]
  --ver       solo imprime tiempos y texto de cada tramo (no renderiza)
  --prueba N  renderiza nada más los primeros N segundos, a la carpeta de pruebas
La lista vive en 562/largos.json: [{"cod","titulo","acento","tramos":[[frase_ini, seg, frase_fin, seg],...],"arreglos":[[frase, nueva],...],"claves":[frase,...]}]"""
import sys, json, time, pathlib, util, ligero
import tanda_562 as B
AQUI = pathlib.Path(__file__).parent
OUT = B.OUT / "Versiones largas"
AJ = json.loads((AQUI / "562/ajustes.json").read_text())

if __name__ == "__main__":
    args = sys.argv[1:]; ver = "--ver" in args; prueba = None
    if "--prueba" in args:
        i = args.index("--prueba"); prueba = float(args[i + 1]); del args[i:i + 2]
    solo = {a for a in args if not a.startswith("--")}
    T = json.loads((AQUI / "562/largos.json").read_text())
    reg = AQUI / "562/largos_tanda.json"; hechos = json.loads(reg.read_text()) if reg.exists() else {}
    for c in T:
        cod = c["cod"]
        if solo and cod not in solo: continue
        tr = [(B.t_ini(a, ca), B.t_fin(b, cb)) for a, ca, b, cb in c["tramos"]]
        ws = B.corregidas(c, tr)
        if ver:
            print(f"\n== {cod} | {c['titulo']} | bruto {sum(b - a for a, b in tr):.0f} s")
            for a, b in tr:
                t = util.texto(ws, a, b).split(); print(f"  {a:.1f}-{b:.1f}: {' '.join(t[:14])} … {' '.join(t[-12:])}")
            continue
        sal = (pathlib.Path(sys.argv[0]).parent / "pruebas" / f"{cod}.mp4") if prueba else OUT / B.nombre(c)
        firma = json.dumps([tr, c["titulo"], c.get("acento"), c.get("arreglos"), c.get("claves")], ensure_ascii=False)
        if not solo and not prueba and cod in hechos and sal.exists() and hechos[cod].get("firma") == firma:
            continue
        t0 = time.time()
        try:
            r = ligero.hacer(B.V, ws, tr, c["titulo"], sal, acento=c.get("acento"), claves=c.get("claves", []), propios=AJ.get("propios", []),
                             solo=prueba, cierre=not prueba, tope_der=AJ.get("tope_der"), letreros=AJ.get("letreros", []))
        except Exception as e:
            print(cod, "FALLÓ:", str(e)[-600:], flush=True); continue
        r.update(cod=cod, titulo=c["titulo"], tramos=tr, archivo=sal.name, seg_render=round(time.time() - t0), firma=firma)
        if not prueba:
            hechos[cod] = r; reg.write_text(json.dumps(hechos, ensure_ascii=False, indent=1))
        print(cod, r["dur"], "s | pedazos", r["pedazos"], "| tomas", r["tomas"], "| claves", len(r["claves"]), "| efectos", len(r["efectos"]), "| render", r["seg_render"], "s", flush=True)
    print("LISTO", flush=True)
