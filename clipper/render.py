"""Renderiza un corte del podcast con los dos formatos de Jorge Serratos / Sinergéticos (medidos de los ejemplos de Saúl, 24 nov 2026).
  clip  = 1080x1350. Franja blanca fija arriba (227 px) con el título en Impact negro y la parte fuerte en rojo, TODO el video.
          Abajo el video casi cuadrado (1080x1123) centrado en quien habla. Sin subtítulos y sin logo. Es el formato largo, el que monetiza.
  reel  = 1080x1350 a cuadro completo. Título Bebas blanco con contorno negro los primeros 5 s, luego subtítulos Montserrat
          de 1 a 3 palabras con contorno, logo Sinergéticos Podcast abajo.
Los dos cierran con la tarjeta «Escucha el episodio completo en YouTube / Spotify» (activos/salida.mp4).
El recorte sigue a quien habla: se detectan los cambios de cámara y en cada toma se centra la cara (Apple Vision). Dentro de una toma no se mueve.
uso: render.hacer(video, words, ini, fin, titulo, formato, salida, rojo=None, solo=None)"""
import re, json, subprocess, tempfile, pathlib, statistics
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = pathlib.Path(__file__).parent
PERSONAS = pathlib.Path(__file__).parent / "bin/personas"
F = AQUI / "fuentes"
BEBAS = str(F / "BebasNeue-Regular.ttf"); M_BOLD = str(F / "Montserrat-Bold.ttf")
IMPACT = "/System/Library/Fonts/Supplemental/Impact.ttf"
LOGO, SALIDA = AQUI / "activos/logo.png", AQUI / "activos/salida.mp4"
ROJO = (232, 17, 26, 255); BLANCO = (255, 255, 255, 255); NEGRO = (0, 0, 0, 255)
W, H = 1080, 1350
BANDA = 227                 # alto de la franja blanca del clip
TITULO_REEL = 5.0           # segundos que dura el título del reel
CORRIGE = {"sinérgicos": "Sinergéticos", "sinergicos": "Sinergéticos"}


def sh(cmd, **k):
    return subprocess.run(cmd, capture_output=True, text=True, **k)


def dims(video):
    w, h = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(video)]).stdout.strip().split(",")[:2]
    return int(w), int(h)


# ---------- encuadre ----------
def cortes(video, ini, dur):
    """Segundos (relativos al inicio del corte) donde cambia la cámara."""
    r = sh(["ffmpeg", "-hide_banner", "-ss", f"{ini:.3f}", "-t", f"{dur:.3f}", "-i", str(video), "-an",
            "-vf", "scale=480:-2,select='gt(scene,0.25)',showinfo", "-f", "null", "-"])
    out = []
    for t in (float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)):
        if 0.2 < t < dur - 0.2 and (not out or t - out[-1] > 0.4):
            out.append(t)
    return out


def caras(video, ini, dur, fps=2):
    """[(t relativo, cx)] de la cara más grande, a `fps` muestras por segundo."""
    r = sh([str(PERSONAS), str(video), f"{ini:.3f}", f"{ini + dur:.3f}", str(fps)], timeout=1800)
    try:
        ms = json.loads(r.stdout or "[]")
    except Exception:
        ms = []
    out = []
    for m in ms:
        cs = [c for c in m.get("c", []) if c[2] > 0.05]
        if cs:
            out.append((m["t"] - ini, max(cs, key=lambda c: c[2])[0]))
    return out


def plan_recorte(video, ini, dur, wc, tope_der=None):
    """Tomas [(t_inicio, x)]: una x fija por toma. Parte también donde la cara salta de lugar sin que se haya detectado el corte."""
    VW, _ = dims(video)
    cs = caras(video, ini, dur)
    ts = [0.0] + cortes(video, ini, dur)
    extra = []
    for (t0, a), (t1, b) in zip(cs, cs[1:]):          # salto de cara no explicado por un corte detectado
        if abs(b - a) > 0.12 and not any(t0 - 0.05 <= c <= t1 + 0.05 for c in ts):
            extra.append(round((t0 + t1) / 2, 3))
    ts = sorted(set(ts + extra)) + [dur]
    xmax = (min(VW, tope_der) if tope_der else VW) - wc
    tomas, prev = [], min((VW - wc) // 2, xmax)
    for a, b in zip(ts, ts[1:]):
        xs = [cx for t, cx in cs if a + 0.05 <= t < b]
        x = int(min(max(statistics.median(xs) * VW - wc / 2, 0), xmax)) // 2 * 2 if xs else prev
        if tomas and abs(x - tomas[-1][1]) < 40:       # misma persona, misma toma: no se mueve el recorte
            x = tomas[-1][1]
        prev = x; tomas.append((a, x))
    return tomas, len(extra)


def expr(tomas):
    e = str(tomas[0][1])
    for ant, act in zip(tomas, tomas[1:]):
        d = act[1] - ant[1]
        if d:
            e += f"{'+' if d > 0 else '-'}{abs(d)}*gte(t,{act[0]:.3f})"
    return e


# ---------- gráficos ----------
def partir(pal, f, d, ancho, max_lineas=3, tr=0):
    """Parte una lista de palabras en líneas parejas que quepan en `ancho`. Devuelve listas de índices."""
    largo = lambda idx: sum(d.textlength(pal[i], font=f) + tr * len(pal[i]) for i in idx) + d.textlength(" ", font=f) * (len(idx) - 1)
    for n in range(1, max_lineas + 1):
        mejor = None
        def rec(i, k, acc):
            nonlocal mejor
            if k == 1:
                l = acc + [list(range(i, len(pal)))]
                if all(largo(x) <= ancho for x in l):
                    dif = max(map(largo, l)) - min(map(largo, l))
                    if mejor is None or dif < mejor[0]:
                        mejor = (dif, l)
                return
            for j in range(i + 1, len(pal) - k + 2):
                rec(j, k - 1, acc + [list(range(i, j))])
        if n <= len(pal):
            rec(0, n, [])
        if mejor:
            return mejor[1]
    return [list(range(len(pal)))]


def png_titulo_clip(titulo, rojo, salida):
    """Franja blanca con el título en Impact ensanchado (como el ejemplo): negro, y en rojo las palabras de `rojo`."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, BANDA), fill=BLANCO)
    pal = titulo.upper().split(); q = (rojo or "").upper().split(); rojas = set()
    for i in range(len(pal) - len(q), -1, -1):
        if q and pal[i:i + len(q)] == q:
            rojas = set(range(i, i + len(q))); break
    ANCHA, TR = 1.12, 0                                 # estirado horizontal y espacio entre letras
    px = 72
    while True:
        f = ImageFont.truetype(IMPACT, px); esp = px * 0.24
        wp = lambda p: sum(d.textlength(c, font=f) + TR for c in p) - TR
        ancho = lambda l: (sum(wp(pal[i]) for i in l) + esp * (len(l) - 1)) * ANCHA
        mejor = None
        for corte in range(1, len(pal)):                # dos líneas lo más parejas posible
            l = [list(range(corte)), list(range(corte, len(pal)))]
            dif = abs(ancho(l[0]) - ancho(l[1])) + (220 if (corte in rojas and corte - 1 in rojas) else 0)   # no partir la frase roja
            if mejor is None or dif < mejor[0]:
                mejor = (dif, l)
        lineas = mejor[1] if mejor and len(pal) > 3 else [list(range(len(pal)))]
        if all(ancho(l) <= W * 0.90 for l in lineas) or px <= 48:
            break
        px -= 3
    lh = int(px * 1.28); y = BANDA / 2 - (len(lineas) - 1) * lh / 2 + 2
    for l in lineas:
        w0 = int(ancho(l) / ANCHA) + 8; capa = Image.new("RGBA", (w0, int(px * 1.5)), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa); x = 4
        for i in l:
            for c in pal[i]:
                dc.text((x, capa.height / 2), c, font=f, fill=ROJO if i in rojas else (12, 12, 12, 255), anchor="lm"); x += dc.textlength(c, font=f) + TR
            x += esp - TR
        capa = capa.resize((int(w0 * ANCHA), capa.height), Image.LANCZOS)
        img.alpha_composite(capa, (int((W - capa.width) / 2), int(y - capa.height / 2)))
        y += lh
    img.save(salida)


def contorno(capa, grosor=4, blur=3, fuerza=1.0):
    """Contorno negro suave alrededor del texto (como los ejemplos)."""
    a = capa.split()[3].filter(ImageFilter.MaxFilter(grosor * 2 + 1)).filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, int(v * 1.6 * fuerza)))
    s = Image.new("RGBA", capa.size, (0, 0, 0, 0)); s.putalpha(a)
    out = Image.new("RGBA", capa.size, (0, 0, 0, 0)); out.alpha_composite(s, (0, 3)); out.alpha_composite(capa)
    return out


def png_titulo_reel(titulo, salida):
    """Bebas blanca más delgada que la de fábrica (se adelgaza el trazo) con contorno negro, 2 o 3 líneas, centro en 0.675 del alto."""
    pal = titulo.upper().split(); K = 2; d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10))); px = 150
    while True:
        f = ImageFont.truetype(BEBAS, px); lineas = partir(pal, f, d0, W * 0.64, 3)
        if all(d0.textlength(" ".join(pal[i] for i in l), font=f) <= W * 0.70 for l in lineas) or px <= 100:
            break
        px -= 6
    g = Image.new("L", (W * K, H * K), 0); dg = ImageDraw.Draw(g); fg = ImageFont.truetype(BEBAS, px * K)
    lh = int(px * 0.93); y = H * 0.675 - (len(lineas) - 1) * lh / 2
    for l in lineas:
        dg.text((W * K / 2, y * K), " ".join(pal[i] for i in l), font=fg, fill=255, anchor="mm"); y += lh
    g = g.filter(ImageFilter.MinFilter(5)).resize((W, H), Image.LANCZOS)          # trazo más delgado
    img = Image.new("RGBA", (W, H), (255, 255, 255, 0)); img.putalpha(g)
    contorno(img, 5, 5, 1.2).save(salida)


def limpia(w):
    t = w.strip()
    t = CORRIGE.get(t.lower().strip(".,;:¿?¡!"), t)
    return re.sub(r"[.,;:]+$", "", t)


def frases(ws, max_pal=3, max_car=18):
    out, cur = [], []
    for w in ws:
        largo = sum(len(x["w"]) for x in cur) + len(cur)
        if cur and (len(cur) >= max_pal or largo + len(w["w"]) > max_car or w["s"] - cur[-1]["e"] > 0.5 or cur[-1].get("corte")):
            out.append(cur); cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


SUB_ALTO = 140


def png_sub(texto):
    img = Image.new("RGBA", (W, SUB_ALTO), (0, 0, 0, 0)); d = ImageDraw.Draw(img); px = 50
    f = ImageFont.truetype(M_BOLD, px)
    while d.textlength(texto, font=f) > W * 0.84 and px > 34:
        px -= 2; f = ImageFont.truetype(M_BOLD, px)
    d.text((W / 2, SUB_ALTO / 2), texto, font=f, fill=BLANCO, anchor="mm")
    return contorno(img, 4, 2, 1.4)


def video_subs(ws, dur, desde, tmp, niv=None):
    """ws: palabras ya en tiempo del clip [{"w","s","e"}]. niv: [(t, dB)] del audio del clip, para que cada frase
    aparezca cuando de verdad empieza la voz (Whisper adelanta la primera palabra después de una pausa)."""
    piso = (max(v for _, v in niv) - 24) if niv else None
    def voz_desde(t):
        if not niv: return t
        for (t0, v0), (_, v1) in zip(niv, niv[1:]):
            if t0 >= t and (v0 >= piso and v1 >= piso): return t0 if t0 - t <= 1.5 else t
        return t
    fs = frases([w for w in ws if w["s"] >= desde])
    vacio = tmp / "vacio.png"; Image.new("RGBA", (W, SUB_ALTO), (0, 0, 0, 0)).save(vacio)
    lista, t = [], 0.0
    for n, fr in enumerate(fs):
        a = max(voz_desde(fr[0]["s"]) - 0.04, t); sig = fs[n + 1][0]["s"] - 0.04 if n + 1 < len(fs) else dur
        b = min(fr[-1]["e"] + 0.35, sig)
        if b - a < 0.1:
            continue
        if a > t + 0.001:
            lista.append((vacio, a - t))
        p = tmp / f"s{n}.png"; png_sub(" ".join(w["w"] for w in fr)).save(p)
        lista.append((p, b - a)); t = b
    if dur > t:
        lista.append((vacio, dur - t))
    txt = tmp / "lista.txt"
    txt.write_text("".join(f"file '{p}'\nduration {d:.4f}\n" for p, d in lista) + f"file '{lista[-1][0]}'\n")
    mov = tmp / "subs.mov"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(txt), "-vf", "fps=30,format=argb",
                    "-t", f"{dur:.3f}", "-c:v", "qtrle", str(mov)], check=True)
    return mov, len(fs)


def silencios(video, a, b, umbral=-36, minimo=1.6):
    """Silencios (inicio, fin) en segundos de la grabación dentro de [a, b]."""
    r = sh(["ffmpeg", "-hide_banner", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(video), "-vn", "-af", f"silencedetect=noise={umbral}dB:d={minimo}", "-f", "null", "-"])
    ini = [float(x) for x in re.findall(r"silence_start: ([0-9.\-]+)", r.stderr)]; fin = [float(x) for x in re.findall(r"silence_end: ([0-9.\-]+)", r.stderr)]
    return [(a + max(s, 0), a + e) for s, e in zip(ini, fin)]


def niveles(video, a, b):
    """[(t, dB)] cada ~23 ms entre a y b (volumen RMS de la voz)."""
    r = sh(["ffmpeg", "-hide_banner", "-ss", f"{max(a, 0):.3f}", "-t", f"{b - a:.3f}", "-i", str(video), "-vn", "-ac", "1",
            "-af", "astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"])
    ts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stdout)]
    vs = [max(float(x), -90.0) if x not in ("-inf", "nan") else -90.0 for x in re.findall(r"RMS_level=(-?[0-9.]+|-inf|nan)", r.stdout)]
    return [(max(a, 0) + t, v) for t, v in zip(ts, vs)]


def afinar(video, a, b):
    """Ajusta inicio y fin al borde real de la voz (los tiempos de Whisper pueden irse hasta 1 s):
    el clip arranca 0.08 s antes de la primera sílaba y termina 0.30 s después de la última, nunca a media palabra."""
    def borde(ns, callado):          # primer índice donde hay 3 muestras seguidas calladas (o con voz)
        for i in range(len(ns) - 2):
            if all((v < piso) == callado for _, v in ns[i:i + 3]):
                return i
        return None
    na = niveles(video, a - 0.7, a + 1.8); nb = niveles(video, b - 1.2, b + 1.2)
    tope = max(v for _, v in na + nb); piso = tope - 24
    # inicio
    desp = [x for x in na if x[0] >= a]; antes = [x for x in na if x[0] < a][::-1]
    if desp and all(v < piso for _, v in desp[:3]):              # arranca en silencio: adelantar hasta la voz
        i = borde(desp, False); a2 = desp[i][0] - 0.08 if i is not None else a
    else:                                                         # arranca con voz: retroceder al inicio de esa palabra
        i = borde(antes, True); a2 = antes[i][0] + 0.0 if i is not None else a
    # fin
    desp = [x for x in nb if x[0] >= b]; antes = [x for x in nb if x[0] < b][::-1]
    if antes and all(v < piso for _, v in antes[:3]):            # termina en silencio: dejar 0.30 s después de la última voz
        i = borde(antes, False); b2 = min(b, antes[i][0] + 0.32) if i is not None else b
    else:                                                         # termina a media voz: alargar hasta que calle
        i = borde(desp, True); b2 = desp[i][0] + 0.30 if i is not None else b
    return round(a2, 3), round(b2, 3)


def segmentar(video, tramos, quitar=True):
    """Parte cada tramo en pedazos sin los silencios largos (deja 0.35 s después de la voz y 0.25 s antes de la siguiente)."""
    segs = []
    for a, b in tramos:
        t = a
        if quitar:
            for s, e in silencios(video, a, b):
                if s > t + 0.6 and e < b - 0.3 and (e - 0.25) - (s + 0.35) > 0.8:
                    segs.append((t, s + 0.35)); t = e - 0.25
        segs.append((t, b))
    return [(x, y) for x, y in segs if y - x > 0.3]


def repartir(words, a0, segs):
    """Reparte las palabras de un tramo entre sus pedazos (los que quedan al quitar silencios). a0 = inicio pedido del tramo.
    Whisper estira o adelanta la palabra que sigue a una pausa: se ubica por dónde suena de verdad (su centro, o su final si viene estirada);
    si eso cae en el silencio cortado pasa al pedazo siguiente, y si cae después del final del tramo no se pone.
    Devuelve, por pedazo, [(palabra, inicio, fin)] en segundos de la grabación, ya dentro del pedazo."""
    out = [[] for _ in segs]; fin = segs[-1][1]; ini = min(a0, segs[0][0]) - 0.05
    for w in words:
        if not (ini <= w["s"] < fin):
            continue
        p = (w["s"] + w["e"]) / 2 if w["e"] - w["s"] <= 0.8 else w["e"] - 0.25
        if p >= fin:
            continue
        j = next(k for k, (_, y) in enumerate(segs) if p < y); x, y = segs[j]
        s0 = min(max(w["s"], x), y - 0.15); out[j].append((w, s0, min(max(w["e"], s0 + 0.15), y)))
    return out


def hacer(video, words, tramos, titulo, formato, salida, rojo=None, solo=None, cierre=True, quitar_silencios=True, tope_der=1636, seco=False):
    """tramos = [(ini, fin), ...] en segundos de la grabación; se pegan en ese orden.
    solo=N: nada más los primeros N segundos (pruebas). tope_der: x (en 1920) donde empieza la marca de agua del original, para dejarla fuera."""
    salida = pathlib.Path(salida); salida.parent.mkdir(parents=True, exist_ok=True)
    VW, VH = dims(video); tope = int(tope_der * VW / 1920) if tope_der else None
    alto_v = H - BANDA if formato == "clip" else H
    wc = int(VH * W / alto_v) // 2 * 2
    pedidos = tramos; tramos = [afinar(video, a, b) for a, b in tramos]
    grupos = [segmentar(video, [t], quitar_silencios) for t in tramos]
    if solo:
        t = 0.0
        for g in grupos:
            for k, (x, y) in enumerate(g):
                y = min(y, x + max(solo - t, 0)); g[k] = (x, y); t += y - x
            g[:] = [(x, y) for x, y in g if y - x > 0.05]
    segs = [sg for g in grupos for sg in g]
    pal = [l for (a0, _), g in zip(pedidos, grupos) if g for l in repartir(words, a0, g)]
    inicios = {sum(len(g) for g in grupos[:k]) for k in range(1, len(grupos))}
    dur = sum(y - x for x, y in segs)
    ws, T, saltos, ntomas, niv = [], 0.0, 0, 0, []
    partes, ins = [], []
    for i, (x, y) in enumerate(segs):
        tomas, extra = plan_recorte(video, x, y - x, wc, tope); saltos += extra; ntomas += len(tomas)
        d = y - x
        ins += ["-ss", f"{x:.3f}", "-t", f"{d:.3f}", "-i", str(video)]
        partes.append(f"[{i}:v]crop={wc}:{VH}:'{expr(tomas)}':0,scale={W}:{alto_v}:flags=lanczos,unsharp=5:5:0.4:5:5:0.0,fps=30,setsar=1[v{i}];"
                      f"[{i}:a]aresample=48000,afade=t=in:d=0.03,afade=t=out:st={max(d - 0.03, 0):.3f}:d=0.03[a{i}]")
        if formato == "reel":
            niv += [(t - x + T, v) for t, v in niveles(video, x, y)]
        if i in inicios and ws: ws[-1]["corte"] = True         # tramo nuevo: renglón nuevo
        for w, s0, e0 in pal[i]:
            t = limpia(w["w"])
            if t:
                ws.append({"w": t.upper(), "s": s0 - x + T, "e": e0 - x + T, "corte": bool(re.search(r"[.?!,;:]$", w["w"].strip()))})
        T += d
    if seco:                                                 # solo los renglones de subtítulo, para revisarlos
        return [(round(fr[0]["s"], 1), " ".join(w["w"] for w in fr)) for fr in frases([w for w in ws if w["s"] >= TITULO_REEL])]
    n = len(segs)
    f = ";".join(partes) + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vc][ac];"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp); tit = tmp / "titulo.png"; nf = 0
        ins += ["-i", str(tit)]
        if formato == "clip":
            png_titulo_clip(titulo, rojo, tit)
            f += f"[vc]pad={W}:{H}:0:{BANDA}:white[b];[b][{n}:v]overlay=0:0,format=yuv420p[vm];"
        else:
            png_titulo_reel(titulo, tit)
            subs, nf = video_subs(ws, dur, TITULO_REEL, tmp, niv)
            ins += ["-i", str(LOGO), "-i", str(subs)]
            f += (f"[vc][{n + 1}:v]overlay={(W - 400) // 2}:1195[l];[l][{n}:v]overlay=0:0:enable='lt(t,{TITULO_REEL})'[t];"
                  f"[t][{n + 2}:v]overlay=0:{int(H * 0.684 - SUB_ALTO / 2)}:eof_action=pass,format=yuv420p[vm];")
        f += "[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[am]"
        if cierre:
            k = ins.count("-i"); ins += ["-i", str(SALIDA)]
            f += f";[{k}:v]fps=30,format=yuv420p,setsar=1[vo];[{k}:a]aresample=48000,aformat=channel_layouts=stereo[ao];[vm][am][vo][ao]concat=n=2:v=1:a=1[v][a]"
            mapa = ["-map", "[v]", "-map", "[a]"]
        else:
            mapa = ["-map", "[vm]", "-map", "[am]"]
        guion = tmp / "filtro.txt"; guion.write_text(f)
        cmd = ["nice", "-n", "15", "ffmpeg", "-y", "-loglevel", "error"] + ins + ["-/filter_complex", str(guion)] + mapa + [
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(salida)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr[-900:])
    return {"salida": str(salida), "dur": round(dur, 1), "bruto": round(sum(b - a for a, b in tramos), 1), "pedazos": n, "tomas": ntomas, "saltos_sin_corte": saltos, "frases": nf}
