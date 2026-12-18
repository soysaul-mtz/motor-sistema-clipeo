import json, pathlib, re, unicodedata
def cargar(carpeta):
    c = pathlib.Path(carpeta); f = c / "trans.json"
    if f.exists(): return json.loads(f.read_text())["words"]
    ws = []
    for p in sorted((c / "trans").glob("*.json")): ws += json.loads(p.read_text())
    return ws
def norm(t):
    return re.sub(r"[^a-z0-9ñ ]", "", "".join(ch for ch in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(ch) != "Mn" or ch == "̃"))
def buscar(ws, frase, cerca=None):
    """Índices donde aparece la frase (palabras seguidas). cerca = segundo aproximado para elegir la más cercana."""
    q = norm(frase).split(); n = [norm(w["w"]) for w in ws]; hits = [i for i in range(len(n) - len(q) + 1) if n[i:i + len(q)] == q]
    if cerca is not None and hits: hits.sort(key=lambda i: abs(ws[i]["s"] - cerca))
    return hits
def texto(ws, a, b):
    return " ".join(w["w"] for w in ws if a <= w["s"] < b)
def hms(s): return f"{int(s)//60}:{s%60:05.2f}"
