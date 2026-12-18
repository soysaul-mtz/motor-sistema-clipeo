"""Perfil del público de Facebook (Jorge Serratos + Sinergéticos): edad/sexo por minutos vistos, por tema, y qué da ALCANCE (vistas) en 2026."""
import json, collections, statistics as st
js = json.load(open("js_todo_norm.json")); si = json.load(open("todo_norm.json"))
EDADES = ["13-17","18-24","25-34","35-44","45-54","55-64","65+"]
def suma_edad(vs):
    t = collections.Counter()
    for v in vs:
        for k, n in (v.get("edad") or {}).items(): t[k] += n
    return t
def tabla(t, nombre):
    tot = sum(n for k, n in t.items() if k[0] in "FM")
    if not tot: return
    f = sum(n for k, n in t.items() if k[0] == "F") / tot
    print(f"{nombre}: mujeres {100*f:.0f}% / hombres {100*(1-f):.0f}%  |  " + "  ".join(f"{e} {100*(t['F.'+e]+t['M.'+e])/tot:.0f}%" for e in EDADES))
    return f, sum(t[s+"."+e] for s in "FM" for e in ["45-54","55-64","65+"]) / tot
print("=== EDAD Y SEXO (minutos vistos, videos normales de JS)")
con = [v for v in js if v.get("edad")]
tabla(suma_edad(con), "JS todo")
for a in ["2024","2025","2026"]: tabla(suma_edad([v for v in con if v["fecha"][:4] == a]), "JS " + a)
t = suma_edad([v for v in con if v["fecha"][:4] == "2026"]); tot = sum(n for k, n in t.items() if k[0] in "FM")
print("JS 2026 detalle:", "  ".join(f"{s}{e} {100*t[s+'.'+e]/tot:.0f}%" for e in EDADES for s in "FM"))
print("\n=== PAÍS (minutos vistos, JS 2026)")
p = collections.Counter()
for v in con:
    if v["fecha"][:4] == "2026":
        for k, n in (v.get("pais") or {}).items(): p[k] += n
tp = sum(p.values()); print(", ".join(f"{k} {100*n/tp:.0f}%" for k, n in p.most_common(10)))
print("\n=== POR TEMA: quién lo ve (JS 2025–2026, videos normales)")
rec = [v for v in con if v["fecha"] >= "2025-01-01"]
for tema in sorted(set(v["tema"] for v in rec)):
    vs = [v for v in rec if v["tema"] == tema]; r = tabla(suma_edad(vs), f"{tema} (n={len(vs)})")
def cubo(d):
    return "<20s" if d < 20 else "20-60s" if d < 60 else "60-90s" if d < 90 else "1.5-3min" if d < 180 else "3-6min" if d < 360 else "6-12min" if d < 720 else ">12min"
ORD = ["<20s","20-60s","60-90s","1.5-3min","3-6min","6-12min",">12min"]
def resumen(vs, clave, orden=None, minimo=15):
    g = collections.defaultdict(list)
    for v in vs: g[clave(v)].append(v["vistas"])
    filas = [(k, len(x), st.median(x), sum(x)/len(x), sum(1 for a in x if a >= 100000)/len(x), sum(1 for a in x if a >= 1000000)/len(x), sum(x)) for k, x in g.items() if len(x) >= minimo]
    filas.sort(key=(lambda f: orden.index(f[0])) if orden else (lambda f: -f[3]))
    for k, n, med, prom, p100, p1m, tot in filas:
        print(f"  {k:28s} n={n:5d}  mediana {med:9,.0f}  promedio {prom:10,.0f}  >100K {100*p100:4.1f}%  >1M {100*p1m:4.1f}%  total {tot/1e6:7.1f} M")
for nombre, datos in [("JORGE SERRATOS", js), ("SINERGÉTICOS", si)]:
    for etiqueta, ini, fin in [("ene–jul 2026 (antes del hackeo)", "2026-01-01", "2026-07-31"), ("oct–nov 2026 (después)", "2026-10-01", "2026-11-17")]:
        vs = [v for v in datos if ini <= v["fecha"] <= fin and v["vistas"] > 0]
        if not vs: continue
        print(f"\n=== ALCANCE {nombre} {etiqueta}: {len(vs)} videos, {sum(v['vistas'] for v in vs)/1e6:.0f} M vistas")
        print(" por duración"); resumen(vs, lambda v: cubo(v["dur"]), ORD)
        print(" por tema"); resumen(vs, lambda v: v["tema"])
        print(" por arranque del título"); resumen(vs, lambda v: v["patron"])
        print(" los 15 más vistos:")
        for v in sorted(vs, key=lambda v: -v["vistas"])[:15]: print(f"   {v['vistas']/1e6:5.2f} M  {v['dur']:5.0f}s  {v['fecha']}  [{v['tema']}]  {v['titulo'][:80]}")
