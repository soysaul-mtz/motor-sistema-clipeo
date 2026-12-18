#!/usr/bin/env python3
"""Saca los números del informe de intros a partir de datos/<canal>/intros.json.

    python3 intros.py && python3 informe_intros.py

Todo con público orgánico. Muestra: podcasts grabados de 40 a 120 min con 20 mil vistas o más.
"""
import json, re, statistics as st, sys
import bajar_canal as b

DESDE = sys.argv[1] if len(sys.argv) > 1 else "2024-01-01"
V = {v["id"]: v for v in b.cargar("videos.json")}
F = b.cargar("intros.json")
T = [r for r in F if not r["en_vivo"] and 2400 <= r["dur"] <= 7200 and r["vistas"] >= 20000]
R = [r for r in T if r["fecha"] >= DESDE]
K = ("m1", "m2", "m3", "m10", "m30")


def med(G, k):
    xs = [r[k] for r in G if r.get(k) is not None]
    return st.median(xs) if xs else float("nan")


def fila(nombre, G, extra=""):
    print(f"  {nombre:<34} n {len(G):>3}  " + "  ".join(f"{k} {med(G, k):.2f}" for k in K) +
          f"  %visto {med(G, 'pct_visto'):.1f} {extra}")


def corr(G, a, c):
    P = [(r[a], r[c]) for r in G if r.get(a) is not None and r.get(c) is not None]
    return st.correlation([p[0] for p in P], [p[1] for p in P]) if len(P) > 5 else float("nan")


def tercios(G, k, nombres):
    G = sorted((r for r in G if r.get(k) is not None), key=lambda r: r[k])
    n = len(G) // 3
    for nombre, H in zip(nombres, (G[:n], G[n:2 * n], G[2 * n:])):
        fila(f"{nombre} ({H[0][k]:g}–{H[-1][k]:g})", H)


def capitulos(desc):
    return [(int(h or 0) * 3600 + int(m) * 60 + int(s), t.strip()) for h, m, s, t in
            re.findall(r"(?m)^\s*(?:(\d+):)?(\d{1,2}):(\d{2})\s*[-–—:]?\s*(.+)$", desc)]


def salto(r, minimo=0.02):
    """Primer punto, entre el minuto 2.5 y el 12, donde la curva sube: la gente brincó hasta ahí."""
    for t, s in r["picos"]:
        if 150 <= t <= 720 and s >= minimo:
            return t, s


FE = re.compile(r"\bdios\b|\bfe\b|biblia|espiritual|universo|\balma\b|milagro|bendici|jesús|oraci", re.I)
MENTE = re.compile(r"mente|mental|creencia|emocion|feli[zc]|sufr|autoestima|amor propio|hábito|disciplin|procrastin|miedo|"
                   r"ansiedad|niño interior|herida|sana|energ|manifest|abundan|propósito|cerebro|subconsc", re.I)
DINERO = re.compile(r"invert|inversi|bienes raíces|casas?\b|amazon|ventas?\b|vender|negocio|empres|emprend|dinero|"
                    r"millonari|riqueza|finan|deuda|\bricos?\b|marca|youtube|\bia\b", re.I)
FAMILIA = re.compile(r"\bhij|padre|madre|\bpap[aá]|\bmam[aá]|pareja|matrimonio|relaci[oó]n|\bamor\b|enamor", re.I)


def tema(t):
    fe, me, di, fa = (bool(x.search(t)) for x in (FE, MENTE, DINERO, FAMILIA))
    if fe:
        return "fe y espiritualidad"
    if fa:
        return "familia y pareja"
    if di and me:
        return "dinero con mente o hábitos"
    if di:
        return "dinero y negocios (técnico)"
    if me:
        return "mente, emociones y hábitos"
    return "historia de vida y otros"


print(f"MUESTRA: {len(R)} podcasts desde {DESDE} (de {len(T)} con curva desde {T[0]['fecha']})")

print("\n1. DÓNDE SE VA LA GENTE (parte del público orgánico que sigue viendo)")
for k, nombre in (("v1", "primer 1 % del video"), ("m1", "minuto 1"), ("m2", "minuto 2"), ("m3", "minuto 3"),
                  ("m5", "minuto 5"), ("m10", "minuto 10"), ("m30", "minuto 30")):
    xs = sorted(r[k] for r in R)
    print(f"  {nombre:<22} peores {xs[len(xs) // 10]:.2f}   normal {st.median(xs):.2f}   mejores {xs[-len(xs) // 10]:.2f}")
print("  qué tanto arrastra cada minuto al resto del video (correlación con el minuto 30):",
      "  ".join(f"{k} {corr(R, k, 'm30'):+.2f}" for k in ("v1", "m1", "m2", "m3", "m5", "m10")))

print("\n2. POR AÑO")
for a in sorted({r["fecha"][:4] for r in T}):
    G = [r for r in T if r["fecha"][:4] == a]
    con = [r for r in G if r["con_texto"]]
    av = sum(1 for r in con if r.get("avance_fin"))
    cap = sum(1 for r in G if len(capitulos(V[r["id"]]["descripcion"])) >= 3)
    sal = sum(1 for r in G if salto(r))
    fila(a, G, f"| con avance {av}/{len(con)} | capítulos {100 * cap // len(G)}% | con brinco {100 * sal // len(G)}%")

print("\n3. POR TEMA DEL TÍTULO")
grupos = {}
for r in R:
    grupos.setdefault(tema(r["titulo"]), []).append(r)
for nombre, G in sorted(grupos.items(), key=lambda x: -med(x[1], "m2")):
    fila(nombre, G, f"| vistas (mediana) {int(med(G, 'vistas')):,}")

A = [r for r in R if r.get("avance_fin") and r.get("avance_ubicado", 0) >= 0.4]
print(f"\n4. EL AVANCE (montaje con que abre): {len(A)} podcasts con avance ubicado")
print(f"  dura {med(A, 'avance_fin'):.0f} s (de {min(r['avance_fin'] for r in A)} a {max(r['avance_fin'] for r in A)}), "
      f"{med(A, 'avance_palabras'):.0f} palabras, {st.median(len(r['avance_momentos']) for r in A):.0f} momentos del episodio")
for r in A:
    pos = [t / r["dur"] for t in r["avance_momentos"]]
    r["_n_mom"] = len(pos)
    r["_pos"] = round(st.mean(pos), 3)
    r["_primer_tercio"] = round(sum(p < 1 / 3 for p in pos) / len(pos), 2)
    r["_pregunta"] = r["avance_texto"].lstrip().startswith("¿") or "?" in r["avance_texto"][:90]
todas = [t / r["dur"] for r in A for t in r["avance_momentos"]]
print("  de qué quinto del episodio salen sus frases:", [round(sum(i / 5 <= p < (i + 1) / 5 for p in todas) / len(todas), 2) for i in range(5)])
print("  correlación con minuto 1 / 2 / 10:")
for k, nombre in (("avance_fin", "duración"), ("avance_palabras", "palabras"), ("avance_ritmo", "palabras por segundo"),
                  ("avance_cifras", "cifras que se dicen"), ("avance_preguntas", "preguntas"), ("_n_mom", "número de momentos"),
                  ("_pos", "qué tan adelante del episodio salen"), ("_primer_tercio", "parte que sale del primer tercio")):
    print(f"    {nombre:<36} {corr(A, k, 'm1'):+.2f}  {corr(A, k, 'm2'):+.2f}  {corr(A, k, 'm10'):+.2f}")
print("  por cifras en el avance:")
tercios(A, "avance_cifras", ("pocas cifras", "algunas", "muchas cifras"))
print("  por cifras, solo en podcasts de dinero y negocios:")
D = [r for r in A if tema(r["titulo"]).startswith("dinero")]
tercios(D, "avance_cifras", ("pocas cifras", "algunas", "muchas cifras"))
print("  por duración del avance:")
tercios(A, "avance_fin", ("corto", "medio", "largo"))
print("  abre con pregunta:")
fila("sí", [r for r in A if r["_pregunta"]])
fila("no", [r for r in A if not r["_pregunta"]])

print("\n5. EL BRINCO (la gente se salta el arranque de la plática)")
S = [(r, salto(r)) for r in R]
si = [(r, x) for r, x in S if x]
print(f"  con brinco entre el minuto 2.5 y el 12: {len(si)} de {len(R)} ({100 * len(si) // len(R)}%)")
q = st.quantiles([x[0] / 60 for _, x in si], n=4)
print(f"  minuto donde aterrizan: {q[0]:.1f} / {q[1]:.1f} / {q[2]:.1f} (cuartiles)   subida mediana {st.median(x[1] for _, x in si):.3f}")
cae = tot = 0
for r, x in si:
    c = capitulos(V[r["id"]]["descripcion"])
    if len(c) >= 3:
        tot += 1
        paso = r["dur"] / 100
        cae += any(-paso * 0.2 <= t - x[0] <= paso * 1.2 for t, _ in c)
print(f"  de los que tienen capítulos, el brinco cae al inicio de un capítulo: {cae} de {tot}")
fila("con brinco", [r for r, x in S if x])
fila("sin brinco", [r for r, x in S if not x])

print("\n6. LOS 12 MEJORES Y LOS 12 PEORES AL MINUTO 2")
O = sorted(R, key=lambda r: -r["m2"])
for nombre, G in (("mejores", O[:12]), ("peores", O[-12:])):
    print("  " + nombre)
    for r in G:
        print(f"    {r['id']} {r['fecha']} m1 {r['m1']:.2f} m2 {r['m2']:.2f} m10 {r['m10']:.2f}  {tema(r['titulo'])[:18]:<18} {r['titulo'][:62]}")
