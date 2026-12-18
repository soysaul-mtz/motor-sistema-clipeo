"""Qué nicho paga más por minuto en Facebook (Jorge Serratos y Sinergéticos).
Facebook no da la ganancia por video, solo la de la página por día. Aquí se reparte cada video en los días en que se vio
(curva medida en maduracion.py), se saca qué parte de los minutos de cada día fue de cada tema y se ve con qué temas sube o baja
lo que paga la página por cada mil minutos, comparando siempre contra el mismo mes.
uso: python paga_por_nicho.py [desde=2026-01-01]   → imprime tablas y guarda paga_por_nicho.json"""
import json, re, sys, subprocess, collections, statistics as st, datetime as dt, unicodedata, urllib.request, urllib.parse
from pathlib import Path
import numpy as np
M = Path(__file__).parent
DESDE = sys.argv[1] if len(sys.argv) > 1 else "2026-01-01"
PAGS = {"js": ("116448309978756", "meta-page-token-jorgeserratos", "js_todo_norm.json"), "sinergeticos": ("112343994446588", "meta-page-token-sinergeticos-ws", "todo_norm.json")}
CURVA = [0.33, 0.30, 0.12, 0.08, 0.06, 0.04, 0.03, 0.02, 0.01, 0.01]      # parte de los minutos de un video que cae en cada día desde que se publica
def norm(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
LEET = str.maketrans("43105", "aeios")
NICHOS = [
 ("Fe y Dios", r"\bdios\b|jesus|cristo|biblia|iglesia|oracion|\borar\b|\bfe\b|pecado|infierno|cielo|alma|milagro|cura\b|curas|sacerdot|religion|catolic|cristian|espiritu santo|bendicion"),
 ("Místico y energía", r"brujeria|ritual|energia|atraccion|universo|manifest|vibra|constelac|karma|chakra|tarot|astrol"),
 ("Pareja e infidelidad", r"espos|marido|pareja|infiel|divorci|matrimoni|novi[oa]|\bex\b|enamor|casad|amante|sexo|relacion|hombres?\b|mujer"),
 ("Hijos y crianza", r"hij[oa]|nin[oa]|crianza|mama|papa|padre|madre|bebe|adolesc|pijamad|educar"),
 ("Salud y cuerpo", r"dorm|comer|comida|diabet|salud|cancer|cuerpo|magnesio|cafe|ayuno|vejez|juventud|envejec|piel|corazon|doctor|enferm|aliment|azucar|grasa|peso|gym|ejercicio|cerebro|memoria|higado|rinon|colesterol|hormona|vitamina|dieta|longev|sangre|dolor|sueno"),
 ("Dinero e inversión", r"dinero|pobre|rico|millonari|deuda|ahorr|invert|inversion|tarjeta|credito|lujo|sueldo|abundan|riqueza|finanz|bolsa|quiebra|dolares|pesos"),
 ("Negocios y trabajo", r"negocio|vender|venta|empresa|emprend|trabaj|client|jefe|emplead|lider|marca|contenido|redes|exito|disciplin|habito|meta"),
 ("Adicciones y crimen", r"drog|adicc|carcel|narco|cigarr|alcohol|asesin|secuestr|robo|psicopat|preso"),
 ("Mente y emociones", r"feliz|felicidad|soledad|ansiedad|estres|depresi|mente|ego|autoestima|amor propio|miedo|perdon|trauma|emocion|terapia"),
 ("Tecnología e IA", r"\bia\b|inteligencia artificial|chatgpt|tecnolog|robot|celular|internet|app\b"),
]
def nicho(t):
    n = norm(re.sub(r"\b(?=\w*[a-zA-Z])(?=\w*\d)[\w*]+\b", lambda m: m.group(0).translate(LEET).replace("*", ""), t))
    for k, p in NICHOS:
        if re.search(p, n): return k
    return "Otro"
def banda(v):
    d = v["dur"]; return "menos de 1 min" if d < 60 else "1 a 3 min" if d < 180 else "3 a 5 min" if d < 300 else "más de 5 min"

def serie(pid, llave, metrica, a, fin):
    pt = subprocess.run(["security", "find-generic-password", "-s", llave, "-w"], capture_output=True, text=True).stdout.strip(); out = {}
    while a < fin:
        b = min(a + dt.timedelta(days=90), fin)
        q = urllib.parse.urlencode(dict(metric=metrica, period="day", since=a, until=b, access_token=pt))
        for m in json.load(urllib.request.urlopen(f"https://graph.facebook.com/v25.0/{pid}/insights?{q}", timeout=120)).get("data", []):
            for v in m["values"]:
                val = v["value"]; val = val.get("microAmount", 0) / 1e6 if isinstance(val, dict) else val
                out[(dt.date.fromisoformat(v["end_time"][:10]) - dt.timedelta(days=1)).isoformat()] = val or 0      # la etiqueta es el día siguiente
        a = b
    return out

def analizar(nom, pid, llave, arch):
    a = dt.date.fromisoformat(DESDE); fin = dt.date.today() + dt.timedelta(days=1)
    E = serie(pid, llave, "monetization_approximate_earnings", a, fin); T = {d: x / 60000 for d, x in serie(pid, llave, "page_video_view_time", a, fin).items()}
    V = [v for v in json.load(open(M / arch)) if v["ms"] > 0 and v["fecha"] >= (a - dt.timedelta(days=12)).isoformat()]
    for v in V: v["nicho"] = nicho(v["titulo"]) if v["titulo"].strip() else "Otro"; v["banda"] = banda(v)
    porDia = collections.defaultdict(lambda: collections.Counter()); porBanda = collections.defaultdict(lambda: collections.Counter())
    for v in V:
        f = dt.date.fromisoformat(v["fecha"]); mins = v["ms"] / 60000
        for i, p in enumerate(CURVA):
            d = (f + dt.timedelta(days=i)).isoformat(); porDia[d][v["nicho"]] += mins * p; porBanda[d][v["banda"]] += mins * p
    corte = max(v["fecha"] for v in V)
    dias = [d for d in sorted(E) if DESDE <= d <= corte and T.get(d, 0) > 20000 and E[d] > 1 and sum(porDia[d].values()) > 5000]
    tasa = {d: 1000 * E[d] / T[d] for d in dias}
    medMes = {m: st.median([tasa[d] for d in dias if d[:7] == m]) for m in set(d[:7] for d in dias)}
    rel = np.array([tasa[d] / medMes[d[:7]] for d in dias])
    est = np.array([sum(porDia[d].values()) for d in dias]); real = np.array([T[d] for d in dias])
    print(f"\n################ {nom}: {len(dias)} días del {dias[0]} al {dias[-1]} · {len(V):,} videos")
    print(f"paga mediana por mil minutos: {st.median(tasa.values()):.3f} USD · minutos repartidos contra minutos reales de la página: correlación {np.corrcoef(est, real)[0, 1]:.2f}, cubren {100 * est.sum() / real.sum():.0f} %")
    print("por mes (paga por mil minutos):", "  ".join(f"{m[5:]}: {medMes[m]:.2f}" for m in sorted(medMes)))
    res = {"dias": len(dias), "por_mes": {m: round(medMes[m], 3) for m in sorted(medMes)}}
    for nombre, tabla in [("nicho", porDia), ("duración", porBanda)]:
        claves = sorted(set(k for d in dias for k in tabla[d]))
        X = np.array([[tabla[d][k] / (sum(tabla[d].values()) or 1) for k in claves] for d in dias])
        coef, *_ = np.linalg.lstsq(X, rel, rcond=None)
        # error por remuestreo de días
        rng = np.random.default_rng(1); B = []
        for _ in range(300):
            i = rng.integers(0, len(dias), len(dias)); B.append(np.linalg.lstsq(X[i], rel[i], rcond=None)[0])
        lo, hi = np.percentile(B, 10, axis=0), np.percentile(B, 90, axis=0)
        print(f"\n  por {nombre}: índice de paga (1.00 = lo normal de su mes) · rango probable · parte de los minutos · días en que fue más de la tercera parte y lo que pagó la página esos días")
        res[nombre] = {}
        for j in np.argsort(-coef):
            k = claves[j]; parte = X[:, j].mean(); fuertes = [rel[i] for i in range(len(dias)) if X[i, j] >= 0.34]
            print(f"   {k:22} {coef[j]:5.2f}  ({lo[j]:.2f} a {hi[j]:.2f})  {100 * parte:4.1f} %  {len(fuertes):3} días  {st.median(fuertes):.2f}" if fuertes else f"   {k:22} {coef[j]:5.2f}  ({lo[j]:.2f} a {hi[j]:.2f})  {100 * parte:4.1f} %    0 días")
            res[nombre][k] = {"indice": round(float(coef[j]), 2), "bajo": round(float(lo[j]), 2), "alto": round(float(hi[j]), 2), "parte": round(float(parte), 3), "dias_fuertes": len(fuertes), "paga_dias_fuertes": round(st.median(fuertes), 2) if fuertes else None}
    # de dónde es el público de cada nicho (solo videos normales traen país)
    pais = collections.defaultdict(collections.Counter)
    for v in V:
        for c, x in (v.get("pais") or {}).items(): pais[v["nicho"]][c] += x
    if pais:
        print("\n  público por nicho (parte del tiempo visto): Estados Unidos · México")
        res["pais"] = {}
        for k in sorted(pais, key=lambda k: -pais[k].get("US", 0) / (sum(pais[k].values()) or 1)):
            tot = sum(pais[k].values()) or 1; print(f"   {k:22} EU {100 * pais[k].get('US', 0) / tot:4.1f} %  MX {100 * pais[k].get('MX', 0) / tot:4.1f} %")
            res["pais"][k] = {"US": round(pais[k].get("US", 0) / tot, 3), "MX": round(pais[k].get("MX", 0) / tot, 3)}
    return res

if __name__ == "__main__":
    out = {nom: analizar(nom, *cfg) for nom, cfg in PAGS.items()}
    (M / "paga_por_nicho.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
