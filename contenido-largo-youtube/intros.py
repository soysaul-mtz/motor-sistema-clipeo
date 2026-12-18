#!/usr/bin/env python3
"""Mide la intro de cada podcast con su curva de retención y la cruza con lo que se dijo.

    python3 intros.py            # rehace datos/<canal>/intros.json y muestra el resumen
    python3 intros.py ver ID     # la ficha de un video: curva por minuto, picos y texto de la intro

Qué sale por video (intros.json):
Todo se mide con el público ORGÁNICO (sin quien llegó por anuncio pagado, que se va en segundos).
  v1            parte del público que ve el primer 1 % del video
  m1 m2 m3 m5   parte del público que sigue al minuto 1, 2, 3 y 5 (interpolado de los 100 puntos)
  m10 m30       lo mismo al minuto 10 y al 30
  rel_intro     cómo aguanta la intro contra videos parecidos de YouTube (0 a 1; 0.5 es lo normal)
  cuerpo        de los que pasaron el minuto 3, cuántos siguen al minuto 30
  avance_fin    segundo en que acaba el avance (el montaje de frases con que abre) y, en `platica`,
                el segundo en que empieza la plática; `avance_texto` es lo que se dijo en el avance
  avance_momentos  de qué segundos del episodio sale cada frase del avance; `avance_ubicado` es la
                parte del avance que se pudo encontrar en la plática
  saludo        segundo del primer «bienvenidos…», si se detecta
  picos         momentos donde la gente regresa o salta para verlos: [segundo, subida]
  m3_todo       el minuto 3 contando también al público de anuncios
  pagado        parte de las vistas que llegó por publicidad pagada
La curva trae 100 puntos por video: en un podcast de 70 min cada punto son 42 s.
"""
import json, os, re, statistics, sys
import bajar_canal as b

PODCAST = 2400          # segundos: de aquí para arriba cuenta como podcast


_junto = {}


def curva(vid, carpeta="retencion_org"):
    """Curva del público orgánico (por defecto) o de todo el público (carpeta="retencion")."""
    p = os.path.join(b.BASE, carpeta, vid + ".json")
    if os.path.exists(p):
        return json.load(open(p))
    if carpeta not in _junto:
        _junto[carpeta] = b.cargar(carpeta + ".json") or {}
    return _junto[carpeta].get(vid, [])


def en(filas, dur, seg, col=1):
    """Valor de la curva en el segundo pedido. Cada punto se toma a la mitad de su tramo."""
    pts = [((f[0] - 0.005) * dur, f[col]) for f in filas]
    if seg <= pts[0][0]:
        return pts[0][1]
    for (t0, a0), (t1, a1) in zip(pts, pts[1:]):
        if t0 <= seg <= t1:
            return a0 + (a1 - a0) * (seg - t0) / (t1 - t0)
    return pts[-1][1]


def texto(vid):
    p = os.path.join(b.BASE, "transcripciones", vid + ".txt")
    if not os.path.exists(p):
        return []
    lin = []
    for l in open(p):
        m = re.match(r"(\d+):(\d+) (.*)", l.strip())
        if m:
            lin.append((int(m[1]) * 60 + int(m[2]), m[3]))
    return lin


SALUDO = re.compile(r"bienvenid[oa]s?\b|un episodio más|un nuevo episodio|sinerg[eé]ticos|el d[ií]a de hoy (tenemos|nos acompaña|tengo)|"
                    r"muchas gracias por (estar|acompañar|aceptar)|gracias por (estar aqu[ií]|acompañarnos)", re.I)


def saludo(lin, tope=420):
    """Segundo del primer saludo: ahí acaba el avance y empieza la plática."""
    for t, x in lin:
        if t > tope:
            break
        if t >= 15 and SALUDO.search(x):
            return t
    return None


def avance(lin, tope=240):
    """El avance es el montaje de frases fuertes con que abre el podcast, antes de la cortinilla.
    Se detecta por el primer hueco de 7 s o más sin voz entre el segundo 20 y el 240.
    Devuelve (segundo en que acaba el avance, segundo en que empieza la plática, texto del avance)."""
    voz = [(t, re.sub(r"\[[^\]]*\]", " ", x).strip()) for t, x in lin]
    voz = [(t, x) for t, x in voz if x]
    for (t0, _), (t1, _) in zip(voz, voz[1:]):
        if t0 > tope:
            break
        if t0 >= 20 and t1 - t0 >= 7:
            return t0 + 2, t1, " ".join(x for t, x in voz if t <= t0)
    return None, None, ""


def _palabras(x):
    return re.sub(r"[^a-záéíóúñü0-9 ]", " ", re.sub(r"\[[^\]]*\]", " ", x).lower()).split()


def origen(lin, txt, platica, n=5):
    """De qué momento del episodio sale cada frase del avance.
    Busca tramos de 5 palabras del avance en la plática y los junta en momentos (separados por más de 40 s).
    Devuelve (lista de segundos, parte del avance que se pudo ubicar)."""
    cuerpo = [(t, w) for t, x in lin if t >= platica for w in _palabras(x)]
    idx = {}
    for i in range(len(cuerpo) - n + 1):
        idx.setdefault(tuple(w for _, w in cuerpo[i:i + n]), cuerpo[i][0])
    av = _palabras(txt)
    hall, cub, i = [], 0, 0
    while i <= len(av) - n:
        k = tuple(av[i:i + n])
        if k in idx:
            hall.append(idx[k]); cub += n; i += n
        else:
            i += 1
    mom = []
    for t in sorted(hall):
        if not mom or t - mom[-1][-1] > 40:
            mom.append([t])
        else:
            mom[-1].append(t)
    return [m[0] for m in mom], round(cub / max(len(av), 1), 2)


CIFRA = re.compile(r"\b\d[\d.,]*\b|\b(mil|millón|millones|dólares|pesos|por ciento)\b", re.I)


def picos(filas, dur, desde=0.04):
    """Puntos donde la curva sube en vez de bajar (la gente regresa o salta ahí)."""
    a = [f[1] for f in filas]
    sal = []
    for i in range(1, len(a)):
        if filas[i][0] < desde:
            continue
        sube = a[i] - a[i - 1]
        if sube > 0.012 and sube > 0.03 * a[i - 1]:
            sal.append([round((filas[i][0] - 0.01) * dur), round(sube, 3)])
    return sal


def ficha(v, m, traf=None):
    f = curva(v["id"])
    if len(f) < 100:
        return None
    d = v["dur"]
    todo = curva(v["id"], "retencion")
    lin = texto(v["id"])
    s = saludo(lin)
    r = {
        "id": v["id"], "titulo": v["titulo"], "fecha": v["fecha"][:10], "dur": d, "en_vivo": v["en_vivo"],
        "vistas": v["vistas"],
        "v1": round(f[0][1], 3),
        **{k: round(en(f, d, t), 3) for k, t in (("m1", 60), ("m2", 120), ("m3", 180), ("m5", 300),
                                                 ("m10", 600), ("m30", 1800))},
        "rel_intro": round(statistics.mean(x[2] for x in f if (x[0] - 0.005) * d <= 180 or x[0] <= 0.03), 3),
        "rel_todo": round(statistics.mean(x[2] for x in f), 3),
        "saludo": s, "picos": picos(f, d),
    }
    r["cuerpo"] = round(r["m30"] / r["m3"], 3) if r["m3"] else None
    fin, ini, txt = avance(lin)
    if fin:
        pal = len(txt.split())
        r.update(avance_fin=fin, platica=ini, avance_palabras=pal, avance_ritmo=round(pal / fin, 2),
                 avance_preguntas=txt.count("?"), avance_cifras=len(CIFRA.findall(txt)),
                 en_platica=round(en(f, d, ini), 3), avance_texto=txt)
        mom, cub = origen(lin, txt, ini)
        r.update(avance_momentos=mom, avance_ubicado=cub)
    r["con_texto"] = bool(lin)
    if len(todo) == 100:
        r["m3_todo"] = round(en(todo, d, 180), 3)          # con el público de anuncios incluido
    if traf:
        total = sum(x[0] for x in traf.values()) or 1
        r["pagado"] = round(traf.get("ADVERTISING", [0])[0] / total, 3)
        for k, nombre in (("SUBSCRIBER", "de_subs"), ("RELATED_VIDEO", "de_sugeridos"), ("YT_SEARCH", "de_busqueda")):
            r[nombre] = round(traf.get(k, [0])[0] / total, 3)
    if s:
        r["en_saludo"] = round(en(f, d, s), 3)
    if m:
        r.update(min_vistos=m.get("estimatedMinutesWatched"), prom_seg=m.get("averageViewDuration"),
                 pct_visto=m.get("averageViewPercentage"), subs=m.get("subscribersGained"),
                 ingreso=m.get("estimatedRevenue"), vistas_a=m.get("views"))
    return r


def armar():
    met = b.cargar("metricas.json", {})
    traf = b.cargar("trafico.json", {})
    sal = []
    for v in b.cargar("videos.json"):
        if v["dur"] >= PODCAST and v["privacidad"] == "public":
            r = ficha(v, met.get(v["id"]), traf.get(v["id"]))
            if r:
                sal.append(r)
    sal.sort(key=lambda r: r["fecha"])
    b.guardar("intros.json", sal)
    return sal


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else float("nan")


def resumen(F):
    print(f"Podcasts con curva: {len(F)}  ({F[0]['fecha']} → {F[-1]['fecha']})")
    print("\nMediana de público que sigue, por año:")
    print("  año   n    1%   min1  min2  min3  min5  min10 min30  rel_intro  % visto")
    for a in sorted({r["fecha"][:4] for r in F}):
        G = [r for r in F if r["fecha"][:4] == a]
        print(f"  {a} {len(G):4d}  " + "  ".join(f"{med(r[k] for r in G):.2f}" for k in
              ("v1", "m1", "m2", "m3", "m5", "m10", "m30")) + f"     {med(r['rel_intro'] for r in G):.2f}"
              f"      {med(r.get('pct_visto') for r in G):.1f}")
    R = [r for r in F if r["fecha"] >= "2025-01-01" and not r["en_vivo"] and r["vistas"] >= 20000]
    R.sort(key=lambda r: -r["m3"])
    print(f"\nDesde 2025, grabados, 20 mil vistas o más: {len(R)}")
    for nombre, G in (("LOS 15 QUE MÁS RETIENEN AL MINUTO 3", R[:15]), ("LOS 15 QUE MENOS", R[-15:])):
        print("\n" + nombre)
        for r in G:
            print(f"  {r['id']} {r['fecha']} min3 {r['m3']:.2f} rel {r['rel_intro']:.2f} saludo "
                  f"{str(r['saludo'] or '-'):>4} vistas {r['vistas']:>9,}  {r['titulo'][:58]}")


def ver(vid):
    v = next(x for x in b.cargar("videos.json") if x["id"] == vid)
    f = curva(vid)
    r = ficha(v, b.cargar("metricas.json", {}).get(vid), b.cargar("trafico.json", {}).get(vid))
    print(v["titulo"], "|", v["fecha"][:10], "|", round(v["dur"] / 60), "min |", f"{v['vistas']:,} vistas")
    print({k: r[k] for k in ("v1", "m1", "m2", "m3", "m5", "m10", "m30", "rel_intro", "saludo", "cuerpo")})
    print("picos:", [(f"{t // 60}:{t % 60:02d}", s) for t, s in r["picos"]])
    print("\nIntro (primeros 4 min):")
    for t, x in texto(vid):
        if t > 240:
            break
        print(f"  {t // 60}:{t % 60:02d} {x}")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "ver":
        ver(sys.argv[2])
    else:
        resumen(armar())
