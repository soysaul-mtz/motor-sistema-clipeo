"""Formato LARGO «ligero» (10 dic 2026): versión larga de un tema del podcast con edición limpia.
  1080x1350 a cuadro completo siguiendo a quien habla. Sin franja blanca y sin música.
  Título 5 s (Montserrat, blanco con la parte fuerte en amarillo), luego subtítulos en minúsculas de 2 a 4 palabras.
  Frases clave: salen en amarillo, con acercamiento y un «pop». Los cortes de silencio alternan un acercamiento leve para que no brinque.
  Efectos de sonido: whoosh al abrir, en cada unión de tramos y al pasar a la tarjeta final; pop en cada frase clave. Nada más.
uso: ligero.hacer(video, words, tramos, titulo, salida, acento=None, claves=[], propios=[], tope_der=1636)"""
import re, subprocess, tempfile, pathlib
from PIL import Image, ImageDraw, ImageFont
import render, util
from render import W, H, sh, dims, contorno, partir

F = render.F
T_BOLD, T_XBOLD = str(F / "Montserrat-Bold.ttf"), str(F / "Montserrat-ExtraBold.ttf")
SFX = render.AQUI / "activos/sfx"
AMARILLO = (255, 212, 59, 255); BLANCO = (255, 255, 255, 255)
TITULO = 5.0
Z_CORTE, Z_CLAVE = 1.06, 1.12
GAN = {"whoosh": -13.0, "pop": -9.0}       # dB sobre el archivo (los dos tocan casi 0 dB): quedan por debajo de la voz
SUB_ALTO = 150


def png_titulo(titulo, acento, salida):
    pal = titulo.split(); q = (acento or "").split(); ac = set()
    for i in range(len(pal) - len(q), -1, -1):
        if q and [util.norm(x) for x in pal[i:i + len(q)]] == [util.norm(x) for x in q]:
            ac = set(range(i, i + len(q))); break
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10))); px = 80
    while True:
        f = ImageFont.truetype(T_XBOLD, px); lineas = partir(pal, f, d0, W * 0.80, 3)
        if all(d0.textlength(" ".join(pal[i] for i in l), font=f) <= W * 0.84 for l in lineas) or px <= 54:
            break
        px -= 4
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    lh = int(px * 1.16); y = H * 0.675 - (len(lineas) - 1) * lh / 2; esp = d.textlength(" ", font=f)
    for l in lineas:
        x = (W - sum(d.textlength(pal[i], font=f) for i in l) - esp * (len(l) - 1)) / 2
        for i in l:
            d.text((x, y), pal[i], font=f, fill=AMARILLO if i in ac else BLANCO, anchor="lm"); x += d.textlength(pal[i], font=f) + esp
        y += lh
    contorno(img, 5, 6, 1.25).save(salida)


def png_sub(texto, clave):
    img = Image.new("RGBA", (W, SUB_ALTO), (0, 0, 0, 0)); d = ImageDraw.Draw(img); px = 62 if clave else 54
    fuente = T_XBOLD if clave else T_BOLD; f = ImageFont.truetype(fuente, px)
    while d.textlength(texto, font=f) > W * 0.86 and px > 36:
        px -= 2; f = ImageFont.truetype(fuente, px)
    d.text((W / 2, SUB_ALTO / 2), texto, font=f, fill=AMARILLO if clave else BLANCO, anchor="mm")
    return contorno(img, 4, 4, 1.3)


def marcar_claves(ws, claves):
    """Pone w["clave"]=número en las palabras de cada frase clave, en TODAS las veces que se dice. Devuelve las que no encontró."""
    flat, idx = [], []
    for i, w in enumerate(ws):
        for p in util.norm(w["w"]).split():
            flat.append(p); idx.append(i)
    faltan, k = [], 0
    for fr in claves:
        q = util.norm(fr).split(); hits = [j for j in range(len(flat) - len(q) + 1) if flat[j:j + len(q)] == q]
        if not hits:
            faltan.append(fr)
        for j in hits:
            for i in set(idx[j:j + len(q)]):
                ws[i]["clave"] = k
            k += 1
    return faltan


def lineas(ws, max_pal=4, max_car=24):
    out, cur = [], []
    for w in ws:
        largo = sum(len(x["w"]) for x in cur) + len(cur)
        if cur and (len(cur) >= max_pal or largo + len(w["w"]) > max_car or w["s"] - cur[-1]["e"] > 0.5 or cur[-1]["fin"] or cur[-1]["coma"]
                    or w.get("clave") != cur[-1].get("clave")):
            out.append(cur); cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def texto(fr, propios):
    """Minúsculas, con mayúscula solo al iniciar oración y en nombres propios."""
    out = []
    for w in fr:
        t = re.sub(r"[.,;:]+$", "", w["w"].strip())
        base = util.norm(t)
        if base in propios:
            t = re.sub(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]+", propios[base], t, count=1) if " " not in t else t
        else:
            t = t.lower()
            if w["ini"]:
                t = re.sub(r"[a-záéíóúñü]", lambda m: m.group(0).upper(), t, count=1)
        out.append(t)
    return " ".join(out)


def video_subs(fs, dur, tmp, niv, propios):
    piso = (max(v for _, v in niv) - 24) if niv else None
    def voz_desde(t):
        if not niv: return t
        for (t0, v0), (_, v1) in zip(niv, niv[1:]):
            if t0 >= t and (v0 >= piso and v1 >= piso): return t0 if t0 - t <= 1.5 else t
        return t
    vacio = tmp / "vacio.png"; Image.new("RGBA", (W, SUB_ALTO), (0, 0, 0, 0)).save(vacio)
    lista, t, marcas = [], 0.0, {}
    for n, fr in enumerate(fs):
        a = max(voz_desde(fr[0]["s"]) - 0.04, t); sig = fs[n + 1][0]["s"] - 0.04 if n + 1 < len(fs) else dur
        b = min(fr[-1]["e"] + 0.35, sig)
        k = fr[0].get("clave")
        if k is not None:
            m = marcas.setdefault(k, [a, b]); m[1] = max(m[1], b)
        if b - a < 0.1:
            continue
        if a > t + 0.001:
            lista.append((vacio, a - t))
        p = tmp / f"s{n}.png"; png_sub(texto(fr, propios), k is not None).save(p)
        lista.append((p, b - a)); t = b
    if dur > t:
        lista.append((vacio, dur - t))
    txt = tmp / "lista.txt"
    txt.write_text("".join(f"file '{p}'\nduration {d:.4f}\n" for p, d in lista) + f"file '{lista[-1][0]}'\n")
    mov = tmp / "subs.mov"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(txt), "-vf", "fps=30,format=argb",
                    "-t", f"{dur:.3f}", "-c:v", "qtrle", str(mov)], check=True)
    return mov, sorted(marcas.values())


def entre(ints):
    return "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in ints) or "0"


def hacer(video, words, tramos, titulo, salida, acento=None, claves=(), propios=(), solo=None, cierre=True, tope_der=1636, seco=False, letreros=()):
    """seco=True: no renderiza; devuelve las líneas de subtítulo [(segundo, texto, es_clave)] para revisarlas."""
    salida = pathlib.Path(salida); salida.parent.mkdir(parents=True, exist_ok=True)
    VW, VH = dims(video); tope = int(tope_der * VW / 1920) if tope_der else None
    wc = int(VH * W / H) // 2 * 2
    pedidos = tramos; tramos = [render.afinar(video, a, b) for a, b in tramos]
    grupos = [[(round(x * 30) / 30, round(y * 30) / 30) for x, y in render.segmentar(video, [t], True)] for t in tramos]
    if solo:
        t = 0.0
        for g in grupos:
            for k, (x, y) in enumerate(g):
                y = min(y, x + max(solo - t, 0)); g[k] = (x, y); t += y - x
            g[:] = [(x, y) for x, y in g if y - x > 0.05]
    segs, uniones, pal = [], [], []                          # uniones: índice de seg donde empieza un tramo nuevo
    for (a0, _), g in zip(pedidos, grupos):
        if not g: continue
        if segs: uniones.append(len(segs))
        segs += g; pal += render.repartir(words, a0, g)
    dur = sum(y - x for x, y in segs)
    ws, T, niv, partes, ins, ini_seg, ntomas = [], 0.0, [], [], [], [], 0
    for i, (x, y) in enumerate(segs):
        tomas, _ = render.plan_recorte(video, x, y - x, wc, tope); ntomas += len(tomas); d = y - x; ini_seg.append(T)
        ins += ["-ss", f"{x:.3f}", "-t", f"{d:.3f}", "-i", str(video)]
        cw, ch = wc, VH
        tapa = [l[2] if len(l) > 2 else 0.80 for l in letreros if l[0] < y and x < l[1]]
        if tapa:                                              # letrero quemado abajo (ver letreros.py): se usa solo la parte de arriba
            fr = min(tapa); cw, ch = int(wc * fr) // 2 * 2, int(VH * fr) // 2 * 2; tomas = [(t, tx + (wc - cw) // 2) for t, tx in tomas]
        partes.append(f"[{i}:v]crop={cw}:{ch}:'{render.expr(tomas)}':0,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4:5:5:0.0,fps=30,setsar=1[v{i}];"
                      f"[{i}:a]aresample=48000,afade=t=in:d=0.03,afade=t=out:st={max(d - 0.03, 0):.3f}:d=0.03[a{i}]")
        niv += [(t - x + T, v) for t, v in render.niveles(video, x, y)]
        if i in uniones and ws: ws[-1]["fin"] = True          # tramo nuevo: renglón nuevo
        for w, s0, e0 in pal[i]:
            c = w["w"].strip()
            if c:
                ws.append({"w": c, "s": s0 - x + T, "e": e0 - x + T, "fin": bool(re.search(r"[.?!]$", c)), "coma": bool(re.search(r"[,;:]$", c))})
        T += d
    for a, b in zip([None] + ws, ws):
        b["ini"] = a is None or a["fin"]
    faltan = marcar_claves(ws, claves)
    assert solo or not faltan, ("frases clave que no encontré", faltan)
    prop = {util.norm(p): p for p in propios}
    if seco:
        return [(round(fr[0]["s"], 1), texto(fr, prop), fr[0].get("clave") is not None) for fr in lineas([w for w in ws if w["s"] >= TITULO])]
    n = len(segs)
    f = ";".join(partes) + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vc][ac];"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp); tit = tmp / "titulo.png"
        png_titulo(titulo, acento, tit)
        subs, marcas = video_subs(lineas([w for w in ws if w["s"] >= TITULO]), dur, tmp, niv, prop)
        k0 = n; ins += ["-loop", "1", "-framerate", "30", "-t", f"{TITULO + 0.3:.2f}", "-i", str(tit), "-i", str(render.LOGO), "-i", str(subs)]
        # acercamientos: leve en segmentos alternos (disimula el corte de silencio) y más marcado en las frases clave
        alternos = [(ini_seg[i], ini_seg[i] + segs[i][1] - segs[i][0]) for i in range(n) if i % 2 == 1]
        def rama(z):
            zw, zh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
            return f"scale={zw}:{zh}:flags=bicubic,crop={W}:{H}:{(zw - W) // 2}:{int((zh - H) * 0.30)}"
        f += (f"[vc]split=3[b0][b1][b2];[b1]{rama(Z_CORTE)}[z1];[b2]{rama(Z_CLAVE)}[z2];"
              f"[b0][z1]overlay=0:0:enable='{entre(alternos)}'[y1];[y1][z2]overlay=0:0:enable='{entre(marcas)}'[y2];"
              f"[{k0}:v]format=rgba,fade=t=out:st={TITULO - 0.25:.2f}:d=0.25:alpha=1[tt];"
              f"[y2][{k0 + 1}:v]overlay={(W - 400) // 2}:1195[l];[l][tt]overlay=0:0:eof_action=pass[t];"
              f"[t][{k0 + 2}:v]overlay=0:{int(H * 0.684 - SUB_ALTO / 2)}:eof_action=pass,format=yuv420p[vm];")
        # efectos de sonido
        fx = [(0.0, "whoosh")] + [(max(ini_seg[u] - 0.18, 0), "whoosh") for u in uniones] + [(a, "pop") for a, _ in marcas]
        if cierre: fx.append((max(dur - 0.30, 0), "whoosh"))
        k = k0 + 3; etiquetas = []
        for j, (t, nom) in enumerate(sorted(fx)):
            ins += ["-i", str(SFX / f"{nom}.mp3")]
            f += f"[{k + j}:a]aresample=48000,aformat=channel_layouts=stereo,volume={GAN[nom]}dB,adelay={int(t * 1000)}:all=1[s{j}];"; etiquetas.append(f"[s{j}]")
        f += ("[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[voz];"
              f"[voz]{''.join(etiquetas)}amix=inputs={len(etiquetas) + 1}:normalize=0:duration=first,alimiter=limit=0.84:level=false[am]")
        if cierre:
            kk = ins.count("-i"); ins += ["-i", str(render.SALIDA)]
            f += f";[{kk}:v]fps=30,format=yuv420p,setsar=1[vo];[{kk}:a]aresample=48000,aformat=channel_layouts=stereo[ao];[vm][am][vo][ao]concat=n=2:v=1:a=1[v][a]"
            mapa = ["-map", "[v]", "-map", "[a]"]
        else:
            mapa = ["-map", "[vm]", "-map", "[am]"]
        guion = tmp / "filtro.txt"; guion.write_text(f)
        cmd = ["nice", "-n", "15", "ffmpeg", "-y", "-loglevel", "error"] + ins + ["-/filter_complex", str(guion)] + mapa + [
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(salida)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr[-900:])
    return {"salida": str(salida), "dur": round(dur, 1), "bruto": round(sum(b - a for a, b in tramos), 1), "pedazos": n, "tomas": ntomas,
            "claves": [[round(a, 2), round(b, 2)] for a, b in marcas], "efectos": [[round(t, 2), nom] for t, nom in sorted(fx)]}
