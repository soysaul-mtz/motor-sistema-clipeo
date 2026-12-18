"""¿Cuánto tarda un video en juntar sus vistas? Compara las vistas de la foto del 24 nov 2026 (todo_norm) con las de hoy, según la edad que tenía cada video ese día."""
import json, subprocess, requests, time, datetime as dt, statistics as st, collections
G = "https://graph.facebook.com/v25.0/"; FOTO = dt.datetime(2026, 11, 25, 0, 30)   # 24 nov ~18:30 de México, en UTC
res = []
for nombre, arch, llave in [("SIN", "todo_norm.json", "meta-page-token-sinergeticos-ws"), ("JS", "js_todo_norm.json", "meta-page-token-jorgeserratos")]:
    PT = subprocess.run(["security","find-generic-password","-s",llave,"-w"],capture_output=True,text=True).stdout.strip()
    vs = [v for v in json.load(open(arch)) if "2026-10-01" <= v["fecha"] <= "2026-11-24"]
    for i in range(0, len(vs), 40):
        lote = vs[i:i+40]
        try: r = requests.get(G, params={"ids": ",".join(v["id"] for v in lote), "fields": "views,created_time", "access_token": PT}, timeout=60).json()
        except Exception as e: print("fallo", str(e)[:80]); continue
        for v in lote:
            x = r.get(v["id"])
            if x and "views" in x:
                c = dt.datetime.strptime(x["created_time"][:19], "%Y-%m-%dT%H:%M:%S")
                res.append({"pag": nombre, "id": v["id"], "edad": (FOTO - c).total_seconds()/86400, "antes": v["vistas"], "hoy": x["views"], "dur": v["dur"], "titulo": v["titulo"]})
    print(nombre, len(vs), "pedidos,", sum(1 for x in res if x["pag"] == nombre), "con dato")
json.dump(res, open("maduracion.json", "w"), ensure_ascii=False)
CUB = [(0,1,"menos de 1 día"),(1,2,"1–2 días"),(2,3,"2–3 días"),(3,5,"3–5 días"),(5,7,"5–7 días"),(7,10,"7–10 días"),(10,14,"10–14 días"),(14,21,"14–21 días"),(21,60,"más de 21")]
for grupo in ["SIN", "JS", "TODO"]:
    print("\n", grupo, "— qué parte de las vistas de hoy (9 días después) ya tenía")
    for a, b, et in CUB:
        g = [x for x in res if (grupo == "TODO" or x["pag"] == grupo) and a <= x["edad"] < b and x["hoy"] >= 500]
        if len(g) < 3: continue
        rz = [min(1, x["antes"]/x["hoy"]) for x in g]
        cambio = sum(1 for x in g if (x["antes"] < 100000) != (x["hoy"] < 100000))
        print(f"  {et:15s} n={len(g):3d}  suma {100*sum(x['antes'] for x in g)/sum(x['hoy'] for x in g):5.1f}%  mediana {100*st.median(rz):5.1f}%  peor cuarto {100*sorted(rz)[len(rz)//4]:5.1f}%  cruzaron 100K después: {cambio}")
print("\nLos que más crecieron después de la foto:")
for x in sorted(res, key=lambda x: -(x["hoy"] - x["antes"]))[:12]: print(f"  {x['pag']} edad {x['edad']:4.1f} d  {x['antes']:>9,} → {x['hoy']:>9,}  {x['dur']:.0f}s  {x['titulo'][:50]}")
