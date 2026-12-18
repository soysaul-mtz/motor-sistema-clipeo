#!/usr/bin/env python3
"""Conecta un canal de YouTube en modo de solo lectura y guarda la llave en el Llavero.

Uso:
    python3 conectar.py                 # busca el archivo de credencial en ~/Downloads
    python3 conectar.py ruta/al.json    # o se le pasa la ruta

Qué hace:
 1. Lee el archivo de credencial de Google Cloud (tipo «App de escritorio»).
 2. Abre el navegador para que el dueño del canal elija el canal y dé «Permitir».
 3. Guarda en el Llavero la credencial y la llave de renovación. No imprime ninguna.
 4. Pregunta a YouTube qué canal quedó conectado y lo muestra.

Permisos que pide (los tres de solo lectura):
 - youtube.readonly                  lista de videos, títulos, vistas
 - yt-analytics.readonly             retención, minutos vistos, fuentes de tráfico
 - yt-analytics-monetary.readonly    ingreso estimado por video
"""
import base64, glob, hashlib, http.server, json, os, secrets, subprocess, sys
import urllib.parse, urllib.request

PERMISOS = [
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
    "https://www.googleapis.com/auth/yt-analytics-monetary.readonly",
]
SERVICIO_CLIENTE = "youtube-oauth-cliente"
SERVICIO_LLAVE = "youtube-oauth"          # una entrada por canal (cuenta = id del canal)
ESPERA = 600                              # segundos para dar «Permitir»


def guardar(servicio, cuenta, valor):
    subprocess.run(["security", "add-generic-password", "-U", "-s", servicio,
                    "-a", cuenta, "-w", valor], check=True, capture_output=True)


def leer(servicio, cuenta=None):
    c = ["security", "find-generic-password", "-s", servicio, "-w"]
    if cuenta:
        c[4:4] = ["-a", cuenta]
    r = subprocess.run(c, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def credencial(ruta=None):
    """Devuelve (id, secreto). La toma del archivo y la deja en el Llavero."""
    if not ruta:
        hallados = sorted(glob.glob(os.path.expanduser("~/Downloads/client_secret*.json")),
                          key=os.path.getmtime)
        ruta = hallados[-1] if hallados else None
    if ruta:
        d = json.load(open(ruta))
        d = d.get("installed") or d.get("web") or d
        guardar(SERVICIO_CLIENTE, "cliente",
                json.dumps({"id": d["client_id"], "secreto": d["client_secret"]}))
        print("Credencial leída de", os.path.basename(ruta), "y guardada en el Llavero.")
    g = leer(SERVICIO_CLIENTE)
    if not g:
        sys.exit("No encontré el archivo de credencial en Descargas ni en el Llavero.")
    g = json.loads(g)
    return g["id"], g["secreto"]


def pedir(url, datos=None, llave=None):
    cab = {"Authorization": "Bearer " + llave} if llave else {}
    cuerpo = urllib.parse.urlencode(datos).encode() if datos else None
    with urllib.request.urlopen(urllib.request.Request(url, cuerpo, cab), timeout=60) as r:
        return json.load(r)


def main():
    cid, sec = credencial(sys.argv[1] if len(sys.argv) > 1 else None)

    recibido = {}

    class Receptor(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if "code" in q or "error" in q:
                recibido.update({k: v[0] for k, v in q.items()})
                texto = ("Listo. Ya puedes cerrar esta pestaña y volver con Claude."
                         if "code" in q else "No se dio el permiso. Vuelve con Claude.")
            else:
                texto = "Esperando…"
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(f"<h2 style='font-family:sans-serif'>{texto}</h2>".encode())

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), Receptor)
    srv.timeout = 5
    regreso = f"http://127.0.0.1:{srv.server_port}"
    verificador = secrets.token_urlsafe(64)
    reto = base64.urlsafe_b64encode(hashlib.sha256(verificador.encode()).digest()).rstrip(b"=").decode()
    estado = secrets.token_urlsafe(16)
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
        "client_id": cid, "redirect_uri": regreso, "response_type": "code",
        "scope": " ".join(PERMISOS), "access_type": "offline", "prompt": "consent",
        "code_challenge": reto, "code_challenge_method": "S256", "state": estado,
    })
    print("Abriendo el navegador. Si no abre, pega esta liga en el navegador donde está tu sesión:")
    print(url, flush=True)
    subprocess.run(["open", url])

    for _ in range(ESPERA // 5):
        srv.handle_request()
        if recibido:
            break
    srv.server_close()
    if "code" not in recibido:
        sys.exit("No llegó el permiso: " + recibido.get("error", "se acabó el tiempo de espera"))
    if recibido.get("state") != estado:
        sys.exit("La respuesta no corresponde a esta solicitud; se descarta.")

    t = pedir("https://oauth2.googleapis.com/token", {
        "code": recibido["code"], "client_id": cid, "client_secret": sec,
        "redirect_uri": regreso, "grant_type": "authorization_code",
        "code_verifier": verificador,
    })
    if "refresh_token" not in t:
        sys.exit("Google no devolvió llave de renovación; hay que repetir el permiso.")

    canales = pedir("https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true",
                    llave=t["access_token"]).get("items", [])
    if not canales:
        sys.exit("La cuenta elegida no tiene canal de YouTube. Repite y elige el canal correcto.")
    c = canales[0]
    guardar(SERVICIO_LLAVE, c["id"], t["refresh_token"])
    print("\nCanal conectado:", c["snippet"]["title"])
    print("Id del canal:", c["id"])
    print("Videos:", c["statistics"].get("videoCount"),
          "| Suscriptores:", c["statistics"].get("subscriberCount"),
          "| Vistas:", c["statistics"].get("viewCount"))
    print("Permisos dados:", t.get("scope", "").replace("https://www.googleapis.com/auth/", ""))
    print("Llave guardada en el Llavero como «%s» (cuenta %s)." % (SERVICIO_LLAVE, c["id"]))


if __name__ == "__main__":
    main()
