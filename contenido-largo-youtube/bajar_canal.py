#!/usr/bin/env python3
"""Baja los datos del canal de YouTube conectado con conectar.py (solo lectura).

    python3 bajar_canal.py videos        # lista completa de videos con título, fecha, duración y vistas
    python3 bajar_canal.py metricas      # minutos vistos, % visto, suscriptores e ingreso por video
    python3 bajar_canal.py largos        # completa la lista con la búsqueda por duración (la lista de subidas se salta videos)
    python3 bajar_canal.py retencion     # curva de retención (100 puntos) de cada video largo
    python3 bajar_canal.py retencion 480 organico   # la misma curva sin el público de anuncios pagados
    python3 bajar_canal.py trafico       # de dónde llegó la gente a cada video largo
    python3 bajar_canal.py juntar        # une las curvas en un solo archivo: retencion.json
    python3 bajar_canal.py probar ID     # imprime lo que devuelve la API para un video

Todo queda en datos/<canal>/ (junto a este archivo) y se puede cortar y retomar.
La llave vive en el Llavero (servicios «youtube-oauth» y «youtube-oauth-cliente»).
"""
import datetime, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

CANAL = os.environ.get("YT_CANAL", "UCcm-t4sVAZQes5Mqt5kymEw")      # Jorge Serratos
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos", CANAL)
DATOS = "https://www.googleapis.com/youtube/v3/"
ANALITICA = "https://youtubeanalytics.googleapis.com/v2/reports"
LARGO_MIN = 480            # segundos: de aquí para arriba se baja la curva de retención
INICIO = "2010-01-01"

_llave = {"valor": None, "vence": 0}


def secreto(servicio, cuenta=None):
    c = ["security", "find-generic-password", "-s", servicio]
    if cuenta:
        c += ["-a", cuenta]
    r = subprocess.run(c + ["-w"], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Falta «{servicio}» en el Llavero. Corre primero conectar.py.")
    return r.stdout.strip()


def llave():
    if time.time() < _llave["vence"]:
        return _llave["valor"]
    cli = json.loads(secreto("youtube-oauth-cliente"))
    datos = urllib.parse.urlencode({
        "client_id": cli["id"], "client_secret": cli["secreto"],
        "refresh_token": secreto("youtube-oauth", CANAL), "grant_type": "refresh_token",
    }).encode()
    with urllib.request.urlopen("https://oauth2.googleapis.com/token", datos, timeout=60) as r:
        t = json.load(r)
    _llave.update(valor=t["access_token"], vence=time.time() + t.get("expires_in", 3000) - 120)
    return _llave["valor"]


def pedir(url, **q):
    url = url + "?" + urllib.parse.urlencode(q)
    for intento in range(6):
        try:
            req = urllib.request.Request(url, headers={"Authorization": "Bearer " + llave()})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            cuerpo = e.read().decode("utf-8", "replace")[:400]
            if e.code in (429, 500, 503) or "rateLimitExceeded" in cuerpo or "quotaExceeded" in cuerpo and "minute" in cuerpo.lower():
                time.sleep(5 * (intento + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {cuerpo}")
        except (urllib.error.URLError, TimeoutError):
            time.sleep(5 * (intento + 1))
    raise RuntimeError("Sin respuesta tras 6 intentos")


def guardar(nombre, dato):
    os.makedirs(os.path.dirname(os.path.join(BASE, nombre)), exist_ok=True)
    tmp = os.path.join(BASE, nombre + ".tmp")
    json.dump(dato, open(tmp, "w"), ensure_ascii=False)
    os.replace(tmp, os.path.join(BASE, nombre))


def cargar(nombre, defecto=None):
    p = os.path.join(BASE, nombre)
    return json.load(open(p)) if os.path.exists(p) else defecto


def segundos(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def cmd_videos():
    c = pedir(DATOS + "channels", part="contentDetails,snippet,statistics", id=CANAL)["items"][0]
    lista = c["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, pag = [], None
    while True:
        q = dict(part="contentDetails", playlistId=lista, maxResults=50)
        if pag:
            q["pageToken"] = pag
        r = pedir(DATOS + "playlistItems", **q)
        ids += [i["contentDetails"]["videoId"] for i in r["items"]]
        pag = r.get("nextPageToken")
        if len(ids) % 1000 < 50:
            print("  lista:", len(ids), flush=True)
        if not pag:
            break
    # La lista de subidas repite y se salta videos en canales grandes: se quitan los repetidos
    # y se suman los que ya se conocían de corridas anteriores.
    previos = [v["id"] for v in (cargar("videos.json") or [])]
    bruto = len(ids)
    ids = list(dict.fromkeys(ids + previos))
    print("  en la lista:", bruto, "| únicos con lo anterior:", len(ids), flush=True)
    videos = []
    for i in range(0, len(ids), 50):
        r = pedir(DATOS + "videos", part="snippet,contentDetails,statistics,liveStreamingDetails,status",
                  id=",".join(ids[i:i + 50]), maxResults=50)
        for v in r["items"]:
            s, e = v["snippet"], v.get("statistics", {})
            videos.append({
                "id": v["id"], "titulo": s["title"], "fecha": s["publishedAt"],
                "dur": segundos(v["contentDetails"].get("duration")),
                "vistas": int(e.get("viewCount", 0)), "likes": int(e.get("likeCount", 0)),
                "comentarios": int(e.get("commentCount", 0)),
                "descripcion": s.get("description", ""), "etiquetas": s.get("tags", []),
                "en_vivo": "liveStreamingDetails" in v, "privacidad": v["status"]["privacyStatus"],
            })
        if i % 2000 == 0:
            print("  detalle:", len(videos), flush=True)
    guardar("videos.json", videos)
    guardar("canal.json", {"id": CANAL, "titulo": c["snippet"]["title"], "estadisticas": c["statistics"],
                          "bajado": datetime.date.today().isoformat()})
    print("Videos guardados:", len(videos))


def detalle(ids):
    """Datos públicos de una lista de ids (lotes de 50)."""
    videos = []
    for i in range(0, len(ids), 50):
        r = pedir(DATOS + "videos", part="snippet,contentDetails,statistics,liveStreamingDetails,status",
                  id=",".join(ids[i:i + 50]), maxResults=50)
        for v in r["items"]:
            s, e = v["snippet"], v.get("statistics", {})
            videos.append({
                "id": v["id"], "titulo": s["title"], "fecha": s["publishedAt"],
                "dur": segundos(v["contentDetails"].get("duration")),
                "vistas": int(e.get("viewCount", 0)), "likes": int(e.get("likeCount", 0)),
                "comentarios": int(e.get("commentCount", 0)),
                "descripcion": s.get("description", ""), "etiquetas": s.get("tags", []),
                "en_vivo": "liveStreamingDetails" in v, "privacidad": v["status"]["privacyStatus"],
            })
    return videos


def cmd_largos():
    """Completa la lista con la búsqueda por duración (la lista de subidas se salta videos).
    Cada consulta cuesta 100 unidades de cuota; se parte por semestre para no pasar de 500 resultados."""
    videos = cargar("videos.json") or []
    conocidos = {v["id"] for v in videos}
    hallados = set()
    hoy = datetime.date.today()
    for tipo in ("long", "medium"):
        for anio in range(2018, hoy.year + 1):
            for a, b in (("01-01", "07-01"), ("07-01", "01-01")):
                ini = f"{anio}-{a}T00:00:00Z"
                fin = f"{anio + (b == '01-01')}-{b}T00:00:00Z"
                pag = None
                while True:
                    q = dict(part="id", channelId=CANAL, type="video", videoDuration=tipo, order="date",
                             publishedAfter=ini, publishedBefore=fin, maxResults=50)
                    if pag:
                        q["pageToken"] = pag
                    r = pedir(DATOS + "search", **q)
                    hallados |= {i["id"]["videoId"] for i in r.get("items", [])}
                    pag = r.get("nextPageToken")
                    if not pag or not r.get("items"):
                        break
        print(f"  búsqueda {tipo}: {len(hallados)} hallados", flush=True)
    nuevos = sorted(hallados - conocidos)
    videos += detalle(nuevos)
    guardar("videos.json", videos)
    print("Hallados por búsqueda:", len(hallados), "| nuevos:", len(nuevos), "| total:", len(videos))


METRICAS = ("views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,"
            "subscribersGained,subscribersLost,likes,comments,shares,estimatedRevenue")


def cmd_metricas(minimo=0):
    videos = [v for v in cargar("videos.json") if v["dur"] >= minimo]
    hechas = cargar("metricas.json", {})
    hoy = datetime.date.today().isoformat()
    faltan = [v["id"] for v in videos if v["id"] not in hechas]
    print("Videos:", len(videos), "| faltan:", len(faltan), flush=True)
    for i in range(0, len(faltan), 200):
        lote = faltan[i:i + 200]
        r = pedir(ANALITICA, ids="channel==MINE", startDate=INICIO, endDate=hoy, metrics=METRICAS,
                  dimensions="video", filters="video==" + ",".join(lote), maxResults=200, sort="-views")
        nombres = [c["name"] for c in r["columnHeaders"]]
        for fila in r.get("rows", []):
            d = dict(zip(nombres, fila))
            hechas[d.pop("video")] = d
        for vid in lote:
            hechas.setdefault(vid, {})
        guardar("metricas.json", hechas)
        print("  métricas:", i + len(lote), "de", len(faltan), flush=True)


def cmd_retencion(minimo=LARGO_MIN, organico=False, hilos=10):
    """Curva de todo el público (carpeta retencion/) o solo del orgánico (retencion_org/).
    La orgánica deja fuera a quien llegó por anuncio pagado, que se va en segundos y hunde la curva."""
    from concurrent.futures import ThreadPoolExecutor
    carpeta = "retencion_org" if organico else "retencion"
    videos = sorted((v for v in cargar("videos.json") if v["dur"] >= minimo),
                    key=lambda v: -v["vistas"])
    os.makedirs(os.path.join(BASE, carpeta), exist_ok=True)
    hoy = datetime.date.today().isoformat()
    faltan = [v["id"] for v in videos
              if not os.path.exists(os.path.join(BASE, carpeta, v["id"] + ".json"))]
    print("Videos largos:", len(videos), "| faltan:", len(faltan), flush=True)
    llave()                                   # se renueva una vez antes de repartir el trabajo

    def una(vid):
        r = pedir(ANALITICA, ids="channel==MINE", startDate=INICIO, endDate=hoy,
                  metrics="audienceWatchRatio,relativeRetentionPerformance",
                  dimensions="elapsedVideoTimeRatio",
                  filters="video==" + vid + (";audienceType==ORGANIC" if organico else ""))
        guardar(carpeta + "/" + vid + ".json", r.get("rows", []))
        return vid

    with ThreadPoolExecutor(hilos) as grupo:
        for n, _ in enumerate(grupo.map(una, faltan), 1):
            if n % 50 == 0:
                print("  retención:", n, "de", len(faltan), flush=True)
    print("Curvas nuevas:", len(faltan))


def cmd_trafico(minimo=LARGO_MIN, hilos=10):
    """De dónde llegó la gente a cada video largo: {id: {fuente: [vistas, minutos]}}.
    ADVERTISING es publicidad pagada."""
    from concurrent.futures import ThreadPoolExecutor
    hechos = cargar("trafico.json", {})
    hoy = datetime.date.today().isoformat()
    faltan = [v["id"] for v in cargar("videos.json") if v["dur"] >= minimo and v["id"] not in hechos]
    print("Faltan:", len(faltan), flush=True)
    llave()

    def una(vid):
        r = pedir(ANALITICA, ids="channel==MINE", startDate=INICIO, endDate=hoy,
                  metrics="views,estimatedMinutesWatched", dimensions="insightTrafficSourceType",
                  filters="video==" + vid)
        return vid, {f[0]: [f[1], f[2]] for f in r.get("rows", [])}

    with ThreadPoolExecutor(hilos) as grupo:
        for n, (vid, d) in enumerate(grupo.map(una, faltan), 1):
            hechos[vid] = d
            if n % 100 == 0:
                guardar("trafico.json", hechos)
                print("  tráfico:", n, "de", len(faltan), flush=True)
    guardar("trafico.json", hechos)
    print("Videos con tráfico:", len(hechos))


def cmd_juntar():
    """Une las curvas sueltas en un archivo por tipo: retencion.json y retencion_org.json
    {id: [[avance, viendo, relativo], …]}."""
    for carpeta in ("retencion", "retencion_org"):
        d = os.path.join(BASE, carpeta)
        if not os.path.isdir(d):
            continue
        todo = {}
        for f in sorted(os.listdir(d)):
            if f.endswith(".json"):
                filas = json.load(open(os.path.join(d, f)))
                if filas:
                    todo[f[:-5]] = [[round(a, 2), round(x, 4), round(c, 4)] for a, x, c in filas]
        guardar(carpeta + ".json", todo)
        print(carpeta + ".json:", len(todo), "curvas")


def cmd_probar(vid):
    hoy = datetime.date.today().isoformat()
    for nombre, q in [
        ("retención", dict(metrics="audienceWatchRatio,relativeRetentionPerformance",
                           dimensions="elapsedVideoTimeRatio")),
        ("resumen", dict(metrics=METRICAS)),
        ("miniatura", dict(metrics="videoThumbnailImpressions,videoThumbnailImpressionsClickRate")),
        ("tráfico", dict(metrics="views,estimatedMinutesWatched", dimensions="insightTrafficSourceType",
                         sort="-views")),
    ]:
        try:
            r = pedir(ANALITICA, ids="channel==MINE", startDate=INICIO, endDate=hoy,
                      filters="video==" + vid, **q)
            filas = r.get("rows", [])
            print(f"\n[{nombre}] columnas:", [c["name"] for c in r["columnHeaders"]], "| filas:", len(filas))
            for f in filas[:8]:
                print("   ", f)
        except RuntimeError as e:
            print(f"\n[{nombre}] no disponible:", str(e)[:220])


if __name__ == "__main__":
    orden = sys.argv[1] if len(sys.argv) > 1 else ""
    if orden == "videos":
        cmd_videos()
    elif orden == "largos":
        cmd_largos()
    elif orden == "metricas":
        cmd_metricas(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    elif orden == "retencion":
        cmd_retencion(int(sys.argv[2]) if len(sys.argv) > 2 else LARGO_MIN, "organico" in sys.argv)
    elif orden == "trafico":
        cmd_trafico(int(sys.argv[2]) if len(sys.argv) > 2 else LARGO_MIN)
    elif orden == "juntar":
        cmd_juntar()
    elif orden == "probar":
        cmd_probar(sys.argv[2])
    else:
        print(__doc__)
