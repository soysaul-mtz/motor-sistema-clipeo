"""Publica los videos de una tanda en la página de Facebook por Zernio (no por la API directa de Meta).
Solo se usa cuando Saúl lo pide. Lleva registro en <episodio>/zernio.json: no sube ni publica dos veces el mismo.
La lista de videos vive en <episodio>/publicar.json: [{"cod", "archivo" (ruta completa), "titulo"}], en el orden en que salen.
La descripción de cada video es solo su título. Van como video normal (no como reel de 9:16).

uso:
  python publicar_zernio.py <episodio> subir                      sube los archivos a Zernio (no publica nada)
  python publicar_zernio.py <episodio> ahora "LARGO 1"            publica ese video en este momento
  python publicar_zernio.py <episodio> programar HH:MM 5          programa los que falten: el primero a esa hora (hoy, hora de México) y uno cada 5 min
  python publicar_zernio.py <episodio> estado                     cómo va cada uno (estado y liga)

Llave: Llavero, servicio zernio-api-key-3 (o variable ZERNIO_API_KEY). La cuenta se busca por nombre (PAGINA)."""
import sys, json, os, time, subprocess, pathlib, urllib.request, urllib.error, datetime as dt
API = "https://zernio.com/api/v1"; PAGINA = "Sinergeticos"; ZONA = "America/Mexico_City"
AQUI = pathlib.Path(__file__).parent


def llave():
    k = os.environ.get("ZERNIO_API_KEY") or subprocess.run(["security", "find-generic-password", "-s", "zernio-api-key-3", "-w"], capture_output=True, text=True).stdout.strip()
    if not k: sys.exit("Falta la llave de Zernio en el Llavero (zernio-api-key-3).")
    return k


def api(metodo, ruta, cuerpo=None, espera=120):
    req = urllib.request.Request(API + ruta, method=metodo, data=json.dumps(cuerpo).encode() if cuerpo is not None else None,
                                 headers={"Authorization": "Bearer " + llave(), "Content-Type": "application/json", "User-Agent": "clipeo"})
    try:
        with urllib.request.urlopen(req, timeout=espera) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Zernio {metodo} {ruta} -> {e.code}: {e.read().decode()[:400]}")


def cuenta():
    for a in api("GET", "/accounts").get("accounts", []):
        if a.get("platform") == "facebook" and a.get("username") == PAGINA:
            if not a.get("isActive") or a.get("needsReconnection"): sys.exit("La página está desconectada en Zernio: hay que reconectarla.")
            return a["_id"]
    sys.exit(f"No encontré la página de Facebook «{PAGINA}» en este Zernio.")


def subir(p):
    tam = p.stat().st_size
    pre = api("POST", "/media/presign", {"filename": p.name, "contentType": "video/mp4", "mimeType": "video/mp4", "fileSize": tam})
    with open(p, "rb") as fh:
        put = urllib.request.Request(pre["uploadUrl"], method="PUT", data=fh, headers={"Content-Type": "video/mp4", "Content-Length": str(tam)})
        with urllib.request.urlopen(put, timeout=300) as r:
            if r.status != 200: raise RuntimeError(f"HTTP {r.status}")
    return pre["publicUrl"]


def anotar(reg, cod, r):
    post = r.get("post", r); plat = (post.get("platforms") or [{}])[0]
    reg[cod].update(post=post.get("_id"), estado=plat.get("status") or post.get("status"), liga=plat.get("platformPostUrl"),
                    id_fb=plat.get("platformPostId"), error=plat.get("errorMessage") or post.get("error"), programado=post.get("scheduledFor"))
    return reg[cod]


if __name__ == "__main__":
    ep = AQUI / sys.argv[1]; orden = sys.argv[2]
    lista = json.loads((ep / "publicar.json").read_text()); regf = ep / "zernio.json"
    reg = json.loads(regf.read_text()) if regf.exists() else {}
    def guardar(): regf.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
    for v in lista: reg.setdefault(v["cod"], {})

    def media(v):
        z = reg[v["cod"]]
        if not z.get("video_url"):
            t0 = time.time(); z["video_url"] = subir(pathlib.Path(v["archivo"])); guardar()
            print(v["cod"], "archivo arriba en", round(time.time() - t0), "s", flush=True)
        return z["video_url"]

    def cuerpo(v, cta): return {"content": v["titulo"], "mediaItems": [{"type": "video", "url": media(v)}], "platforms": [{"platform": "facebook", "accountId": cta}]}

    if orden == "subir":
        for v in lista:
            try: media(v)
            except Exception as e: print(v["cod"], "FALLÓ la subida:", str(e)[:200], flush=True)
        print("ARCHIVOS LISTOS", sum(bool(reg[v["cod"]].get("video_url")) for v in lista), "de", len(lista), flush=True)
    elif orden == "ahora":
        cta = cuenta()
        for v in lista:
            if v["cod"] not in sys.argv[3:]: continue
            if reg[v["cod"]].get("post"): print(v["cod"], "ya estaba:", reg[v["cod"]].get("estado")); continue
            z = anotar(reg, v["cod"], api("POST", "/posts", {**cuerpo(v, cta), "publishNow": True}, espera=900)); guardar()
            print(v["cod"], z["estado"], z.get("liga") or "", ("AVISO: " + str(z["error"])) if z.get("error") else "", flush=True)
    elif orden == "programar":
        cta = cuenta(); h, m = (int(x) for x in sys.argv[3].split(":")); cada = int(sys.argv[4])
        t = dt.datetime.now().replace(hour=h, minute=m, second=0, microsecond=0)
        for v in lista:
            if reg[v["cod"]].get("post"): continue
            try:
                z = anotar(reg, v["cod"], api("POST", "/posts", {**cuerpo(v, cta), "scheduledFor": t.strftime("%Y-%m-%dT%H:%M:%S"), "timezone": ZONA}, espera=300))
                z["hora"] = t.strftime("%Y-%m-%d %H:%M"); guardar()
                print(v["cod"], z["estado"], z["hora"], ("AVISO: " + str(z["error"])) if z.get("error") else "", flush=True)
            except Exception as e: print(v["cod"], "FALLÓ:", str(e)[:300], flush=True)
            t += dt.timedelta(minutes=cada)
    elif orden == "estado":
        for v in lista:
            z = reg[v["cod"]]
            if z.get("post"):
                try: anotar(reg, v["cod"], api("GET", f"/posts/{z['post']}"))
                except Exception as e: z["error"] = str(e)[:200]
            print(f"{v['cod']:8} {z.get('estado') or 'sin publicar':12} {z.get('hora') or '':16} {z.get('liga') or ''} {('AVISO: ' + str(z['error'])) if z.get('error') else ''}")
        guardar()
