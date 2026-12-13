"""Arma el paquete de datos de titulares (Sinergéticos y Jorge Serratos) para pasárselo a otro Claude.
uso: python paquete_titulares.py   → escribe los CSV y las tablas en ~/Desktop/Datos de titulares - Sinergéticos y Jorge Serratos/
Lee todo_norm.json y js_todo_norm.json (foto del 24 nov 2026)."""
import json, re, csv, collections, statistics as st
from pathlib import Path
M = Path(__file__).parent
SAL = Path.home() / "Desktop" / "Datos de titulares - Sinergéticos y Jorge Serratos"
PAGS = [("Sinergéticos 1+1=3", "todo_norm.json", "sinergeticos"), ("Jorge Serratos", "js_todo_norm.json", "jorge_serratos")]
med = lambda xs: st.median(xs) if xs else 0
def n(t): return re.sub(r"\s+", " ", re.sub(r"[^a-záéíóúñü0-9 ]", "", t.lower())).strip()

def cargar(arch):
    V, ids, firmas = [], set(), set()
    for v in json.load(open(M / arch)):
        t = v["titulo"].strip()
        if not t or v["vistas"] <= 0 or v["id"] in ids: continue
        f = (n(t), v["fecha"], v["vistas"], round(v["dur"]))          # mismo video listado dos veces
        if f in firmas: continue
        ids.add(v["id"]); firmas.add(f); v["titulo"] = re.sub(r"\s+", " ", t); V.append(v)
    V.sort(key=lambda v: (v["fecha"], v["hora"]))
    # base del mes: mediana de vistas de los videos del mismo tipo publicados ese mes en esa página
    g = collections.defaultdict(list)
    for v in V: g[(v["mes"], v["tipo"])].append(v["vistas"])
    gm = collections.defaultdict(list)
    for v in V: gm[v["mes"]].append(v["vistas"])
    visto = {}
    for v in V:
        base = med(g[(v["mes"], v["tipo"])]) if len(g[(v["mes"], v["tipo"])]) >= 15 else med(gm[v["mes"]])
        v["base"] = base; v["rel"] = v["vistas"] / base if base else 0
        k = n(v["titulo"]); v["k"] = k; v["resub"] = k in visto and len(k) >= 15
        visto.setdefault(k, v)
    return V

COLS = ["fecha", "hora_utc", "tipo", "duracion_s", "titulo", "vistas", "veces_la_mediana_del_mes", "minutos_vistos", "seg_promedio_visto",
        "retencion_3s", "retencion_10s", "retencion_30s", "compartidos", "comentarios", "reacciones", "seguidores_ganados", "tema", "arranque", "resubida", "id"]
def fila(v):
    p = lambda x: "" if x is None else round(100 * x, 1)
    return [v["fecha"], v["hora"], v["tipo"], round(v["dur"]), v["titulo"], v["vistas"], round(v["rel"], 2), round(v["ms"] / 60000), round(v["avg"], 1),
            p(v.get("r3")), p(v.get("r10")), p(v.get("r30")), v["comp"], v["coment"], v["reac"], v.get("seg", ""), v["tema"], v["patron"], "si" if v["resub"] else "no", v["id"]]

def rasgos(t):
    k = n(t); pal = k.split(); r = []
    r.append("1–3 palabras" if len(pal) <= 3 else "4–6 palabras" if len(pal) <= 6 else "7–9 palabras" if len(pal) <= 9 else "10–14 palabras" if len(pal) <= 14 else "15+ palabras")
    return r
MARCAS = [("te habla de tú (tu, te, tus, ti)", r"\b(tu|te|tus|ti|contigo)\b"), ("primera persona (yo, me, mi)", r"\b(yo|me|mi|mis)\b"), ("trae un número", r"\d"),
          ("pregunta (¿ ?)", None), ("empieza con «No» o «Nunca»", r"^(no|nunca|jamas|jamás)\b"), ("empieza con «Cómo»", r"^c[oó]mo\b"), ("empieza con «Por qué»", r"^por qu[eé]\b"),
          ("empieza con «Si …»", r"^si\b"), ("empieza con «El/La/Los/Las»", r"^(el|la|los|las)\b"), ("empieza con «Esto / Así / Lo que»", r"^(esto|esta|este|as[ií]|lo que)\b"),
          ("dice «la verdad / el secreto / la clave»", r"\b(la verdad|el secreto|la clave|verdader)"), ("dice «nadie / todos / siempre / nunca»", r"\b(nadie|todos|todo|siempre|nunca|jam[aá]s)\b"),
          ("dice «pobre / rico / millonario»", r"\b(pobres?|ricos?|millonari)"), ("nombra a Dios", r"\bdios\b"), ("dice «hijos / hijo»", r"\bhij[oa]s?\b"),
          ("dice «dinero»", r"\bdinero\b"), ("dice «mujer / hombre / esposo / pareja»", r"\b(mujer|mujeres|hombre|hombres|espos[oa]|pareja|marido)"),
          ("orden directa (deja, haz, cuida, aprende, evita…)", r"^(deja|haz|cuida|aprende|evita|al[eé]jate|ten|usa|utiliza|invierte|ahorra|come|duerme|disfruta|busca|escucha|mira)\b"),
          ("trae emoji", None), ("palabra camuflada (números o * dentro de la palabra)", None)]
def tiene(nombre, patron, t):
    if nombre.startswith("pregunta"): return "?" in t
    if nombre.startswith("trae emoji"): return bool(re.search(r"[\U0001F300-\U0001FAFF☀-➿]", t))
    if nombre.startswith("palabra camuflada"): return bool(re.search(r"(?=\w*[a-zA-Záéíóúñ])(?=\w*\d)\w{3,}|\w\*\w", t)) and not re.search(r"\b\d+(am|pm|k|m|s|x|h|min)\b", t.lower())
    return bool(re.search(patron, t.lower().strip("¿¡ \"'«")))

def linea(nombre, S):
    if len(S) < 30: return None
    rel = [v["rel"] for v in S]
    return f"| {nombre} | {len(S):,} | {med(rel):.2f} | {100 * sum(r >= 3 for r in rel) / len(S):.0f} % | {100 * sum(r >= 10 for r in rel) / len(S):.1f} % | {100 * sum(v['vistas'] >= 1e6 for v in S) / len(S):.1f} % |"
CAB = "| {} | videos | veces la mediana (mediana) | pasan 3× | pasan 10× | pasan 1 M |\n|---|---|---|---|---|---|"

def tablas(nom, V):
    o = [f"## {nom}\n"]
    N = [v for v in V if not v["resub"]]          # primera vez que se publica cada titular
    o.append(f"Videos con titular y vistas: {len(V):,} ({sum(v['tipo'] == 'reel' for v in V):,} reels y {sum(v['tipo'] == 'clip' for v in V):,} videos normales), del {V[0]['fecha']} al {V[-1]['fecha']}. Titulares publicados por primera vez: {len(N):,}. Las tablas de abajo cuentan solo esa primera vez.\n")
    o.append("### Por cómo arranca el titular\n\n" + CAB.format("arranque"))
    for p in sorted(set(v["patron"] for v in N), key=lambda p: -med([v["rel"] for v in N if v["patron"] == p])):
        l = linea(p, [v for v in N if v["patron"] == p]); l and o.append(l)
    o.append("\n### Por tema\n\n" + CAB.format("tema"))
    for p in sorted(set(v["tema"] for v in N), key=lambda p: -med([v["rel"] for v in N if v["tema"] == p])):
        l = linea(p, [v for v in N if v["tema"] == p]); l and o.append(l)
    o.append("\n### Por largo del titular\n\n" + CAB.format("largo"))
    for b in ["1–3 palabras", "4–6 palabras", "7–9 palabras", "10–14 palabras", "15+ palabras"]:
        l = linea(b, [v for v in N if rasgos(v["titulo"])[0] == b]); l and o.append(l)
    o.append("\n### Por rasgo del titular (con el rasgo / sin el rasgo)\n\n| rasgo | videos con el rasgo | mediana con | mediana sin | pasan 10× con | pasan 10× sin |\n|---|---|---|---|---|---|")
    filas = []
    for nombre, pat in MARCAS:
        A = [v for v in N if tiene(nombre, pat, v["titulo"])]; B = [v for v in N if not tiene(nombre, pat, v["titulo"])]
        if len(A) < 30: continue
        h = lambda S: 100 * sum(v["rel"] >= 10 for v in S) / len(S)
        filas.append((med([v["rel"] for v in A]), f"| {nombre} | {len(A):,} | {med([v['rel'] for v in A]):.2f} | {med([v['rel'] for v in B]):.2f} | {h(A):.1f} % | {h(B):.1f} % |"))
    o += [f for _, f in sorted(filas, reverse=True)]
    o.append("\n### Por tipo y duración\n\n" + CAB.format("grupo"))
    for tipo in ["reel", "clip"]:
        for lo, hi, et in [(0, 20, "menos de 20 s"), (20, 60, "20–60 s"), (60, 120, "1–2 min"), (120, 300, "2–5 min"), (300, 1e9, "más de 5 min")]:
            l = linea(f"{'reel' if tipo == 'reel' else 'video normal'}, {et}", [v for v in N if v["tipo"] == tipo and lo <= v["dur"] < hi]); l and o.append(l)
    o.append("\n### Nivel de vistas por etapa (para saber contra qué se compara cada video)\n\n| etapa | videos | mediana de vistas | pasan 100 mil | pasan 1 M | reels / videos normales |\n|---|---|---|---|---|---|")
    for et, a, b in [("2023 jun–dic", "2023-06", "2023-12"), ("2024 ene–abr", "2024-01", "2024-04"), ("2024 may–ago", "2024-05", "2024-08"), ("2024 sep–dic", "2024-09", "2024-12"), ("2025 ene–jun", "2025-01", "2025-06"), ("2025 jul–dic", "2025-07", "2025-12"), ("2026 ene–jul", "2026-01", "2026-07"), ("2026 ago–nov (se publica mucho menos)", "2026-08", "2026-11")]:
        T = [v for v in V if a <= v["mes"] <= b]
        if T: o.append(f"| {et} | {len(T):,} | {med([v['vistas'] for v in T]):,.0f} | {100 * sum(v['vistas'] >= 1e5 for v in T) / len(T):.1f} % | {100 * sum(v['vistas'] >= 1e6 for v in T) / len(T):.1f} % | {sum(v['tipo'] == 'reel' for v in T):,} / {sum(v['tipo'] == 'clip' for v in T):,} |")
    return "\n".join(o) + "\n"

def listas(nom, V):
    o = [f"# {nom}: titulares que más y que menos rindieron\n", "Cada línea: veces la mediana de su mes · vistas · fecha · tipo y duración · tema · titular.\n"]
    x = lambda r: f"{r:.0f}" if r >= 10 else f"{r:.1f}" if r >= 1 else f"{r:.2f}"
    f = lambda v: f"- {x(v['rel'])}× · {v['vistas']:,} · {v['fecha']} · {v['tipo']} {round(v['dur'])} s · {v['tema']} · {v['titulo'][:160]}"
    N = [v for v in V if not v["resub"]]
    for tipo, et in [("reel", "Reels"), ("clip", "Videos normales")]:
        S = sorted([v for v in N if v["tipo"] == tipo], key=lambda v: -v["rel"])
        o.append(f"\n## {et}: los 200 titulares que más rindieron contra su mes\n"); o += [f(v) for v in S[:200]]
    o.append("\n## Los 150 con más vistas en total (cualquier tipo)\n"); o += [f(v) for v in sorted(N, key=lambda v: -v["vistas"])[:150]]
    for a, et in [("2026", "2026"), ("2025", "2025")]:
        S = sorted([v for v in N if v["fecha"].startswith(a)], key=lambda v: -v["rel"])
        if len(S) >= 100: o.append(f"\n## Los 100 mejores de {et}\n"); o += [f(v) for v in S[:100]]
    # titulares repetidos: el mismo texto publicado 3 veces o más
    g = collections.defaultdict(list)
    for v in V:
        if len(v["k"]) >= 15: g[v["k"]].append(v)
    R = [(med([x["rel"] for x in vs]), vs) for vs in g.values() if len(vs) >= 3]
    o.append(f"\n## Titulares probados varias veces (el mismo texto publicado 3 veces o más: {len(R):,})\n\nSirven para separar el titular de la suerte: si rinde cada vez que se publica, el mérito es del titular. Cada línea: mediana de veces la mediana · veces publicado · cuántas pasaron 3× · titular.\n\n### Los 150 que rinden casi siempre\n")
    ff = lambda m, vs: f"- {m:.1f}× · {len(vs)} veces · {sum(x['rel'] >= 3 for x in vs)} pasaron 3× · {vs[0]['tema']} · {vs[0]['titulo'][:160]}"
    R.sort(key=lambda r: -r[0]); o += [ff(m, vs) for m, vs in R[:150]]
    o.append("\n### Los 80 que menos rinden\n"); o += [ff(m, vs) for m, vs in R[-80:]]
    # los de abajo: muestra de los que quedaron por debajo de un tercio de su mes
    import random; random.seed(7)
    B = [v for v in N if v["rel"] <= 0.33 and v["vistas"] >= 300 and v["fecha"] >= "2024-01-01"]
    o.append(f"\n## Muestra de 200 titulares que quedaron en un tercio o menos de lo normal ({len(B):,} en total desde 2024; se dejaron fuera los de menos de 300 vistas, que casi siempre son videos ocultos o borrados y no un titular malo)\n"); o += [f(v) for v in sorted(random.sample(B, min(200, len(B))), key=lambda v: v["rel"])]
    return "\n".join(o) + "\n"

if __name__ == "__main__":
    SAL.mkdir(parents=True, exist_ok=True); partes = []
    for nom, arch, corto in PAGS:
        V = cargar(arch)
        with open(SAL / f"{corto}_videos.csv", "w", newline="", encoding="utf-8-sig") as fh:
            w = csv.writer(fh); w.writerow(COLS); w.writerows(fila(v) for v in V)
        (SAL / f"{corto}_mejores_y_peores.md").write_text(listas(nom, V), encoding="utf-8")
        partes.append(tablas(nom, V)); print(nom, len(V), "videos")
    (SAL / "tablas.md").write_text("\n".join(partes), encoding="utf-8")
    for f in sorted(SAL.iterdir()): print(f.name, f.stat().st_size // 1024, "KB")
