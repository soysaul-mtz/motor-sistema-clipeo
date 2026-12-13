# Estilo reel de podcast (Mac y Windows)

Este archivo trae todo para editar un video de podcast o entrevista en el estilo de los reels de Sinergéticos: video vertical que sigue la cara de quien habla, titular grande los primeros 5 segundos, subtítulos de 1 a 3 palabras, logo abajo y tarjeta final.

Está escrito para que lo lea un Claude con acceso a la computadora (Claude Code o similar). La persona solo le pasa este archivo y su video.

**Para la persona:** dile a tu Claude: «Lee este archivo, instala lo que pide y edita mi video en este estilo». Ten a la mano el video original en horizontal y, si los tienes, tu logo en PNG con fondo transparente y tu tarjeta final en MP4.

## Qué está probado

- **Mac con chip Apple:** probado completo el 4 de diciembre de 2026, con los dos transcriptores, en formato 4:5 y 9:16, con y sin logo y tarjeta final. El resultado sale igual que el reel original.
- **Windows:** el programa no usa nada exclusivo de Mac y se escribió cuidando rutas, consola y archivos temporales de Windows, pero **no se ha corrido en una computadora con Windows**. Si algo falla ahí, revisa la parte 6.
- **Linux:** mismo caso que Windows.

---

## Parte 1. Instalar (una sola vez)

Hace falta Python 3.10 o más nuevo, ffmpeg y cuatro paquetes de Python.

**1. Crea una carpeta de trabajo sin acentos ni espacios en la ruta**, por ejemplo `reel-podcast` en la carpeta de usuario.

**2. Guarda el programa.** Copia el bloque de código de la parte 7 a un archivo llamado `reel.py` dentro de esa carpeta, tal cual, sin cambiarle nada.

**3. Instala ffmpeg y Python si faltan.**

Mac:

```bash
brew install ffmpeg python
```

Windows (PowerShell):

```powershell
winget install Gyan.FFmpeg
winget install Python.Python.3.12
```

Después de instalar en Windows hay que cerrar y volver a abrir la terminal. Comprueba con `ffmpeg -version` y `python --version`.

**4. Crea el entorno e instala los paquetes.**

Mac con chip Apple (M1 en adelante):

```bash
cd ~/reel-podcast
python3 -m venv .venv
.venv/bin/pip install pillow opencv-python numpy mlx-whisper
```

Windows:

```powershell
cd $HOME\reel-podcast
py -m venv .venv
.venv\Scripts\pip install pillow opencv-python numpy faster-whisper
```

Mac con procesador Intel o Linux: igual que Mac, pero con `faster-whisper` en lugar de `mlx-whisper`.

**5. Prueba que arranca.**

```bash
.venv/bin/python reel.py --help          # Mac y Linux
.venv\Scripts\python reel.py --help      # Windows
```

La primera vez que se edite un video, el programa baja solo tres archivos chicos a una carpeta `recursos/` (las dos letras y el detector de caras) y el transcriptor baja su modelo (cerca de 1.6 GB). Necesita internet esa primera vez.

De aquí en adelante los comandos se escriben como `python reel.py …`; usa el Python del entorno (`.venv/bin/python` o `.venv\Scripts\python`).

---

## Parte 2. Editar un video

### Paso 1. Transcribir

```bash
python reel.py transcribir "ruta/al/video.mp4"
```

Deja junto al video dos archivos: `video.transcripcion.txt` (para leer; cada renglón empieza con el segundo en el que se dice) y `video.palabras.json` (cada palabra con su tiempo). Va en pedazos de 10 minutos y se puede interrumpir y seguir.

En Mac con chip Apple va varias veces más rápido que la duración del video. En Windows sin tarjeta gráfica NVIDIA va mucho más lento y un podcast largo puede tardar más de una hora; para probar, transcribe solo un rango con `--desde 600 --hasta 900` (segundos).

Si ya sabes qué tramo quieres, este paso se puede saltar: el paso 3 transcribe solo los tramos que le des.

### Paso 2. Elegir los tramos y el titular

Lee `video.transcripcion.txt` y elige:

- **El cuerpo:** un tramo de 40 segundos a 2 minutos que se entienda solo, con una idea completa.
- **El arranque:** la frase o las dos frases más polémicas o llamativas de ese tramo, de 10 a 20 segundos en total. Van primero aunque en la plática se digan después.
- **El titular:** de 5 a 9 palabras, afirmación directa o duda sin regalar la respuesta, sin palabras técnicas. Tiene que ser verdad contra lo que se dice en el video.

Enséñale a la persona el plan (titular y tramos con su texto) antes de armar el video.

### Paso 3. Armar el reel

Los tramos se escriben como `inicio-fin` en segundos del video original y se pegan en el orden en que se dan. El primero es el arranque.

```bash
python reel.py hacer "video.mp4" --titulo "Lo que a los curas no les gusta decirte" --tramos 4947.4-4955.3 5001.2-5006.3 3326.6-3437.5 --salida "reel 1.mp4" --logo logo.png --cierre tarjeta.mp4
```

Opciones:

| opción | qué hace |
|---|---|
| `--logo logo.png` | Logo abajo, centrado, a 400 px de ancho. PNG con fondo transparente. Si no se pone, sale sin logo. |
| `--cierre tarjeta.mp4` | Tarjeta final que se pega al terminar. Si no se pone, termina en el último cuadro del video. |
| `--alto 1920` | Formato 9:16 (1080 × 1920). Sin esta opción sale en 4:5 (1080 × 1350), que es el del estilo original. |
| `--tope-der 1636` | Si el video original trae una marca de agua a la derecha, el recorte no pasa de esa posición (medida en un ancho de 1920). |
| `--solo 15` | Arma solo los primeros 15 segundos, para una prueba rápida. |
| `--dejar-silencios` | No quita los silencios largos. |
| `--palabras archivo.json` | Usa esas palabras para los subtítulos (ver paso 5). |

Al terminar imprime un resumen: duración, número de tomas, `pedazos_sin_cara` (debe ser 0) y la lista completa de subtítulos.

### Paso 4. Revisar

```bash
python reel.py revisar "reel 1.mp4"
```

Deja `reel 1.revision.jpg`, una hoja con 15 cuadros del reel. Ábrela y revisa contra la lista de la parte 4. Lee también la lista de subtítulos que imprimió el paso 3.

### Paso 5. Corregir palabras y rehacer

El transcriptor se equivoca en nombres propios, marcas y números. Junto al reel queda `reel 1.palabras.json` con las palabras usadas. Corrige ahí el texto de las que estén mal (solo el campo `"w"`, sin tocar los tiempos) y vuelve a armar con las mismas opciones más `--palabras "reel 1.palabras.json"`.

Si una palabra se va a equivocar siempre (el nombre del programa, por ejemplo), agrégala al diccionario `CORRIGE` al inicio de `reel.py`.

---

## Parte 3. Reglas del estilo

**Lienzo:** 1080 × 1350 (4:5), 30 cuadros por segundo. El video llena todo el cuadro.

**Encuadre:**
- Se detecta cada cambio de cámara y la cara más grande de cada toma.
- En cada toma el recorte se centra en esa cara. Dentro de una misma toma el recorte no se mueve.

**Titular:**
- Bebas Neue en mayúsculas, blanca, con el trazo un poco más delgado que el de fábrica y contorno negro suave.
- De 100 a 150 px, en dos o tres líneas parejas que no pasen del 70 % del ancho.
- Centro vertical al 67.5 % del alto.
- Se ve los primeros 5 segundos y desaparece de golpe.

**Subtítulos:**
- Empiezan cuando se va el titular.
- Montserrat Bold en mayúsculas, blanca con contorno negro, 50 px (baja hasta 34 si la frase no cabe en el 84 % del ancho).
- Una sola línea, de 1 a 3 palabras y máximo 18 letras. Sin punto ni coma al final.
- Centro vertical al 68.4 % del alto.
- Cambian al llegar a 3 palabras, al pasar de 18 letras, en una pausa de más de medio segundo o cuando la frase termina en signo de puntuación.
- Cada uno aparece cuando empieza la voz y se queda hasta 0.35 segundos después de su última palabra.

**Logo:** 400 px de ancho, centrado, a 88.5 % del alto, todo el video.

**Corte:**
- El arranque son los 10 a 20 segundos más polémicos del tramo. La pregunta del entrevistador entra solo si el video no se entiende sin ella.
- Cada pedazo empieza 0.08 segundos antes de la primera sílaba y termina 0.30 después de la última. Nunca a media palabra.
- Los silencios de más de 1.6 segundos se quitan.
- En cada unión el audio entra y sale con un desvanecido de 0.03 segundos.
- Sin música, sin efectos de sonido, sin transiciones: corte directo.

**Audio y salida:** volumen parejo a −14 LUFS con picos a −1.5 dB. H.264, audio AAC a 192 kbps.

**Palabras delicadas:** en el titular y los subtítulos se escriben camufladas con números o asteriscos (R*B4RON). Si se dicen en voz alta palabras como abuso o violación, avisa a la persona antes de entregar: el programa no las silencia.

**Tarjeta final:** unos 3.5 segundos, con la invitación a ver el episodio completo.

---

## Parte 4. Lista de revisión antes de entregar

- [ ] El titular se lee completo, sin faltas, y no tapa los ojos ni la boca de quien habla.
- [ ] En cada cuadro de la hoja la cara está dentro del cuadro y cerca del centro.
- [ ] `pedazos_sin_cara` salió en 0. Si no, revisa ese pedazo: el recorte pudo quedar en el centro del video sin nadie.
- [ ] Los subtítulos dicen lo que se oye: nombres propios, marcas y números bien escritos.
- [ ] El video no empieza ni termina a media palabra (escucha los primeros y los últimos 3 segundos).
- [ ] Los primeros 10 a 20 segundos son la parte más fuerte y respaldan el titular.
- [ ] El logo se ve y no lo tapa nada.
- [ ] La duración quedó entre 40 segundos y 2 minutos.

---

## Parte 5. Límites

- Funciona con video horizontal de una o varias cámaras donde en cada toma hay una persona principal. Si en la toma hay dos personas del mismo tamaño, sigue a la de cara más grande.
- Está hecho para español. Para otro idioma cambia `language="es"` en `reel.py` (aparece dos veces).
- No censura audio ni imagen, no pone música y no hace el formato cuadrado con franja blanca.
- El titular lo escribe quien edita; el programa solo lo dibuja.

---

## Parte 6. Si algo falla

| lo que pasa | qué hacer |
|---|---|
| `ffmpeg` o `ffprobe` no se reconoce | No está instalado o falta reabrir la terminal. En Windows: `winget install Gyan.FFmpeg`. |
| «Falta el transcriptor» | Instala `faster-whisper` (o `mlx-whisper` en Mac con chip Apple) dentro del entorno. |
| No puede bajar las letras o el detector | El mensaje trae la dirección y dónde guardarlo: bájalo a mano a la carpeta `recursos/`. |
| Error al cargar `caras.onnx` en Windows | Mueve la carpeta de trabajo a una ruta sin acentos ni eñes. |
| La transcripción va muy lenta en Windows | Es normal sin tarjeta NVIDIA. Transcribe solo el rango necesario con `--desde` y `--hasta`, o salta el paso 1 y da los tramos directo. Para ir más rápido sacrificando exactitud, pon la variable de entorno `REEL_MODELO=small`. |
| En Mac sale un aviso largo que empieza con `objc[...] Class AVFFrameReceiver` | Es un aviso de dos paquetes que traen la misma pieza. No afecta el resultado. |
| El recorte deja a la persona en la orilla | Suele ser una toma abierta con varias personas. Parte el tramo para sacar esa toma o cámbiala por otra parte de la plática. |
| Un subtítulo sale con una palabra mal | Paso 5 de la parte 2. |

---

## Parte 7. El programa (`reel.py`)

Guárdalo completo, sin cambios, como `reel.py`.

```python
"""Reel vertical de podcast: recorte que sigue la cara, titular 5 s, subtitulos de 1 a 3 palabras, logo y tarjeta final.
Funciona en Mac, Windows y Linux. Necesita Python 3.10+, ffmpeg y: pip install pillow opencv-python numpy faster-whisper
(en Mac con chip Apple se puede usar mlx-whisper en lugar de faster-whisper: es mas rapido).

  python reel.py transcribir VIDEO                      -> VIDEO.palabras.json y VIDEO.transcripcion.txt
  python reel.py hacer VIDEO --titulo "..." --tramos 754.2-790.5 801-860 --salida reel.mp4
                       [--logo logo.png] [--cierre tarjeta.mp4] [--alto 1350|1920] [--tope-der 1636] [--solo 15]
                       [--palabras reel.palabras.json]   (rehacer con las palabras ya corregidas)
  python reel.py revisar reel.mp4                       -> reel.revision.jpg (hoja de cuadros para revisar)
"""
import argparse, json, os, pathlib, re, statistics, subprocess, sys, tempfile, unicodedata, urllib.request

AQUI = pathlib.Path(__file__).resolve().parent
REC = AQUI / "recursos"
DESCARGAS = {
    "BebasNeue-Regular.ttf": "https://github.com/google/fonts/raw/main/ofl/bebasneue/BebasNeue-Regular.ttf",
    "Montserrat-Bold.ttf": "https://github.com/JulietaUla/Montserrat/raw/master/fonts/ttf/Montserrat-Bold.ttf",
    "caras.onnx": "https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx",
}
W, H = 1080, 1350            # lienzo; --alto 1920 lo cambia a 9:16
TITULO_SEG = 5.0             # segundos que dura el titular
SUB_ALTO = 140
BLANCO = (255, 255, 255, 255)
MODELO = os.environ.get("REEL_MODELO", "large-v3-turbo")
CORRIGE = {"sinérgicos": "Sinergéticos", "sinergicos": "Sinergéticos"}      # palabras que el transcriptor escribe mal
MALAS = ("suscribete al canal", "amara.org", "gracias por ver", "subtitulos realizados", "no olvides suscribirte")
NICE = ["nice", "-n", "15"] if os.name == "posix" else []


def sh(cmd, **k):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace", **k)


def recurso(nombre):
    """Letras y detector de caras: se bajan una sola vez a la carpeta recursos/ junto a este archivo."""
    p = REC / nombre
    if not p.exists() or p.stat().st_size < 1000:
        REC.mkdir(parents=True, exist_ok=True); print("bajando", nombre, flush=True)
        try:
            urllib.request.urlretrieve(DESCARGAS[nombre], p)
        except Exception:
            try:                                    # Python sin certificados (pasa en algunas Mac): se usan los de certifi
                import ssl, certifi
                with urllib.request.urlopen(DESCARGAS[nombre], context=ssl.create_default_context(cafile=certifi.where())) as r: p.write_bytes(r.read())
            except Exception as e:
                sys.exit(f"No pude bajar {nombre} ({e}). Bajalo a mano de {DESCARGAS[nombre]} y guardalo como {p}")
    return p


def dims(video):
    w, h = sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", video]).stdout.strip().split(",")[:2]
    return int(w), int(h)


def duracion(video):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]).stdout.strip())


# ---------- transcripcion ----------
def _motor():
    pedido = os.environ.get("REEL_MOTOR")
    if pedido != "fw":
        try:
            import mlx_whisper; return "mlx", mlx_whisper
        except Exception:
            if pedido == "mlx": raise
    try:
        from faster_whisper import WhisperModel
    except Exception:
        sys.exit("Falta el transcriptor. Instala uno:  pip install faster-whisper   (o en Mac con chip Apple: pip install mlx-whisper)")
    try:
        import ctranslate2; gpu = ctranslate2.get_cuda_device_count() > 0
    except Exception:
        gpu = False
    return "fw", WhisperModel(MODELO, device="cuda" if gpu else "cpu", compute_type="float16" if gpu else "int8")


def _mala(t):
    n = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    return any(f in n for f in MALAS)


def palabras_rango(video, a, b, motor=None):
    """Palabras [{"w","s","e"}] con tiempos del video original, entre los segundos a y b."""
    motor = motor or _motor(); tipo, m = motor
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        wav = pathlib.Path(tmp) / "a.wav"
        r = sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav])
        if r.returncode: raise RuntimeError(r.stderr[-600:])
        out = []
        if tipo == "mlx":
            r = m.transcribe(str(wav), path_or_hf_repo=f"mlx-community/whisper-{MODELO}", language="es", word_timestamps=True,
                             condition_on_previous_text=False, compression_ratio_threshold=2.2, no_speech_threshold=0.5, logprob_threshold=-0.8)
            for sg in r["segments"]:
                if _mala(sg.get("text", "")): continue
                out += [(w["word"], w["start"], w["end"]) for w in sg.get("words", [])]
        else:
            import wave, numpy as np                    # el audio se lee aqui mismo: evita un choque entre versiones de faster-whisper y PyAV
            with wave.open(str(wav), "rb") as fh: audio = np.frombuffer(fh.readframes(fh.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
            segs, _ = m.transcribe(audio, language="es", word_timestamps=True, condition_on_previous_text=False,
                                   compression_ratio_threshold=2.2, no_speech_threshold=0.5, log_prob_threshold=-0.8)
            for sg in segs:
                if _mala(sg.text or ""): continue
                out += [(w.word, w.start, w.end) for w in (sg.words or [])]
    ws = []
    for w, s, e in out:
        t = w.strip()
        if not t: continue
        if ws and not w.startswith(" ") and not t[0].isalnum() and t[0] not in "¿¡":      # pedazo suelto del transcriptor («29» + «.13»): se pega a la palabra anterior
            ws[-1]["w"] += t; ws[-1]["e"] = round(e + a, 3); continue
        ws.append({"w": t, "s": round(s + a, 3), "e": round(e + a, 3)})
    return ws


def transcribir(video, desde=None, hasta=None):
    """Transcribe en pedazos de 10 min (se puede interrumpir y seguir). Deja VIDEO.palabras.json y VIDEO.transcripcion.txt."""
    video = pathlib.Path(video); total = duracion(video); a0 = desde or 0.0; b0 = min(hasta or total, total)
    carp = video.with_suffix(".trans"); carp.mkdir(exist_ok=True); motor = None; t = a0
    while t < b0 - 1:
        f = carp / f"{int(t):06d}.json"; fin = min(t + 600, b0)
        if not f.exists():
            motor = motor or _motor(); ws = palabras_rango(video, t, fin, motor)
            f.write_text(json.dumps(ws, ensure_ascii=False), encoding="utf-8")
            print(f"transcrito {int(t) // 60}-{int(fin) // 60} min ({len(ws)} palabras)", flush=True)
        t += 600
    todo = []
    for f in sorted(carp.glob("*.json")): todo += json.loads(f.read_text(encoding="utf-8"))
    todo.sort(key=lambda w: w["s"])
    video.with_suffix(".palabras.json").write_text(json.dumps(todo, ensure_ascii=False), encoding="utf-8")
    lineas, cur = [], []
    for w in todo:                                  # renglones para leer: [segundo] texto
        if cur and (w["s"] - cur[-1]["e"] > 0.7 or len(cur) >= 28 or (re.search(r"[.?!]$", cur[-1]["w"]) and len(cur) >= 8)):
            lineas.append(cur); cur = []
        cur.append(w)
    if cur: lineas.append(cur)
    video.with_suffix(".transcripcion.txt").write_text("\n".join(f"[{l[0]['s']:.1f}] " + " ".join(w["w"] for w in l) for l in lineas), encoding="utf-8")
    print("LISTO", len(todo), "palabras ->", video.with_suffix(".transcripcion.txt"), flush=True)
    return todo


# ---------- encuadre ----------
def cortes(video, ini, dur):
    """Segundos (desde el inicio del pedazo) donde cambia la camara."""
    r = sh(["ffmpeg", "-hide_banner", "-ss", f"{ini:.3f}", "-t", f"{dur:.3f}", "-i", video, "-an", "-vf", "scale=480:-2,select='gt(scene,0.25)',showinfo", "-f", "null", "-"])
    out = []
    for t in (float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stderr)):
        if 0.2 < t < dur - 0.2 and (not out or t - out[-1] > 0.4): out.append(t)
    return out


_DET = None
def _detector():
    global _DET
    if _DET is None:
        import cv2
        modelo = recurso("caras.onnx")
        try:
            _DET = cv2.FaceDetectorYN.create(str(modelo), "", (320, 320), 0.6, 0.3, 50)
        except Exception:                           # rutas con acentos en Windows: se carga desde memoria
            _DET = cv2.FaceDetectorYN.create("onnx", modelo.read_bytes(), b"", (320, 320), 0.6, 0.3, 50)
    return _DET


def caras(video, ini, dur, tmp, fps=2):
    """[(t desde el inicio del pedazo, centro x de la cara mas grande de 0 a 1)], a `fps` muestras por segundo."""
    import cv2, numpy as np
    d = pathlib.Path(tmp) / f"caras_{int(ini * 1000)}"; d.mkdir(exist_ok=True)
    sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ini:.3f}", "-t", f"{dur:.3f}", "-i", video, "-an", "-vf", f"fps={fps},scale=640:-2", "-q:v", "4", d / "%05d.jpg"])
    det = _detector(); out = []
    for k, p in enumerate(sorted(d.glob("*.jpg"))):
        img = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_COLOR)
        if img is None: continue
        h, w = img.shape[:2]; det.setInputSize((w, h)); _, fs = det.detect(img)
        fs = [f for f in (fs if fs is not None else []) if f[2] / w > 0.05]
        if fs:
            f = max(fs, key=lambda f: f[2]); out.append((k / fps, float(f[0] + f[2] / 2) / w))
    return out


def plan_recorte(video, ini, dur, wc, tmp, tope_der=None):
    """Tomas [(t_inicio, x)]: una x fija por toma. Tambien parte donde la cara salta de lugar sin corte detectado."""
    VW, _ = dims(video); cs = caras(video, ini, dur, tmp); ts = [0.0] + cortes(video, ini, dur); extra = []
    for (t0, a), (t1, b) in zip(cs, cs[1:]):
        if abs(b - a) > 0.12 and not any(t0 - 0.05 <= c <= t1 + 0.05 for c in ts): extra.append(round((t0 + t1) / 2, 3))
    ts = sorted(set(ts + extra)) + [dur]
    xmax = (min(VW, tope_der) if tope_der else VW) - wc
    tomas, prev = [], min((VW - wc) // 2, xmax)
    for a, b in zip(ts, ts[1:]):
        xs = [cx for t, cx in cs if a + 0.05 <= t < b]
        x = int(min(max(statistics.median(xs) * VW - wc / 2, 0), xmax)) // 2 * 2 if xs else prev
        if tomas and abs(x - tomas[-1][1]) < 40: x = tomas[-1][1]          # misma persona, misma toma: el recorte no se mueve
        prev = x; tomas.append((a, x))
    return tomas, len(extra), len(cs)


def expr(tomas):
    e = str(tomas[0][1])
    for ant, act in zip(tomas, tomas[1:]):
        d = act[1] - ant[1]
        if d: e += f"{'+' if d > 0 else '-'}{abs(d)}*gte(t,{act[0]:.3f})"
    return e


# ---------- graficos ----------
def partir(pal, f, d, ancho, max_lineas=3):
    """Parte las palabras en lineas parejas que quepan en `ancho`."""
    largo = lambda idx: d.textlength(" ".join(pal[i] for i in idx), font=f)
    for n in range(1, max_lineas + 1):
        mejor = None
        def rec(i, k, acc):
            nonlocal mejor
            if k == 1:
                l = acc + [list(range(i, len(pal)))]
                if all(largo(x) <= ancho for x in l):
                    dif = max(map(largo, l)) - min(map(largo, l))
                    if mejor is None or dif < mejor[0]: mejor = (dif, l)
                return
            for j in range(i + 1, len(pal) - k + 2): rec(j, k - 1, acc + [list(range(i, j))])
        if n <= len(pal): rec(0, n, [])
        if mejor: return mejor[1]
    return [list(range(len(pal)))]


def contorno(capa, grosor=4, blur=3, fuerza=1.0):
    """Contorno negro suave alrededor del texto."""
    from PIL import Image, ImageFilter
    a = capa.split()[3].filter(ImageFilter.MaxFilter(grosor * 2 + 1)).filter(ImageFilter.GaussianBlur(blur)).point(lambda v: min(255, int(v * 1.6 * fuerza)))
    s = Image.new("RGBA", capa.size, (0, 0, 0, 0)); s.putalpha(a)
    out = Image.new("RGBA", capa.size, (0, 0, 0, 0)); out.alpha_composite(s, (0, 3)); out.alpha_composite(capa)
    return out


def png_titulo(titulo, salida):
    """Bebas blanca con el trazo adelgazado y contorno negro, 2 o 3 lineas, centro al 67.5 % del alto."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    bebas = str(recurso("BebasNeue-Regular.ttf")); pal = titulo.upper().split(); K = 2; d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10))); px = 150
    while True:
        f = ImageFont.truetype(bebas, px); lineas = partir(pal, f, d0, W * 0.64, 3)
        if all(d0.textlength(" ".join(pal[i] for i in l), font=f) <= W * 0.70 for l in lineas) or px <= 100: break
        px -= 6
    g = Image.new("L", (W * K, H * K), 0); dg = ImageDraw.Draw(g); fg = ImageFont.truetype(bebas, px * K)
    lh = int(px * 0.93); y = H * 0.675 - (len(lineas) - 1) * lh / 2
    for l in lineas:
        dg.text((W * K / 2, y * K), " ".join(pal[i] for i in l), font=fg, fill=255, anchor="mm"); y += lh
    g = g.filter(ImageFilter.MinFilter(5)).resize((W, H), Image.LANCZOS)
    img = Image.new("RGBA", (W, H), (255, 255, 255, 0)); img.putalpha(g)
    contorno(img, 5, 5, 1.2).save(salida)


def limpia(w):
    t = w.strip(); t = CORRIGE.get(t.lower().strip(".,;:¿?¡!"), t)
    return re.sub(r"[.,;:]+$", "", t)


def frases(ws, max_pal=3, max_car=18):
    out, cur = [], []
    for w in ws:
        largo = sum(len(x["w"]) for x in cur) + len(cur)
        if cur and (len(cur) >= max_pal or largo + len(w["w"]) > max_car or w["s"] - cur[-1]["e"] > 0.5 or cur[-1].get("corte")):
            out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return out


def png_sub(texto):
    from PIL import Image, ImageDraw, ImageFont
    fuente = str(recurso("Montserrat-Bold.ttf")); img = Image.new("RGBA", (W, SUB_ALTO), (0, 0, 0, 0)); d = ImageDraw.Draw(img); px = 50
    f = ImageFont.truetype(fuente, px)
    while d.textlength(texto, font=f) > W * 0.84 and px > 34:
        px -= 2; f = ImageFont.truetype(fuente, px)
    d.text((W / 2, SUB_ALTO / 2), texto, font=f, fill=BLANCO, anchor="mm")
    return contorno(img, 4, 2, 1.4)


def video_subs(ws, dur, desde, tmp, niv):
    """Subtitulos como video transparente. Cada frase aparece cuando de verdad empieza la voz (el transcriptor adelanta la primera palabra tras una pausa)."""
    from PIL import Image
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
        if b - a < 0.1: continue
        if a > t + 0.001: lista.append((vacio, a - t))
        p = tmp / f"s{n}.png"; png_sub(" ".join(w["w"] for w in fr)).save(p)
        lista.append((p, b - a)); t = b
    if dur > t: lista.append((vacio, dur - t))
    txt = tmp / "lista.txt"
    txt.write_text("".join(f"file '{p.as_posix()}'\nduration {d:.4f}\n" for p, d in lista) + f"file '{lista[-1][0].as_posix()}'\n", encoding="utf-8")
    mov = tmp / "subs.mov"
    r = sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", txt, "-vf", "fps=30,format=argb", "-t", f"{dur:.3f}", "-c:v", "qtrle", mov])
    if r.returncode: raise RuntimeError(r.stderr[-600:])
    return mov, [" ".join(w["w"] for w in fr) for fr in fs]


# ---------- audio y corte ----------
def silencios(video, a, b, umbral=-36, minimo=1.6):
    r = sh(["ffmpeg", "-hide_banner", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", video, "-vn", "-af", f"silencedetect=noise={umbral}dB:d={minimo}", "-f", "null", "-"])
    ini = [float(x) for x in re.findall(r"silence_start: ([0-9.\-]+)", r.stderr)]; fin = [float(x) for x in re.findall(r"silence_end: ([0-9.\-]+)", r.stderr)]
    return [(a + max(s, 0), a + e) for s, e in zip(ini, fin)]


def niveles(video, a, b):
    """[(t, dB)] cada ~23 ms entre a y b (volumen de la voz)."""
    r = sh(["ffmpeg", "-hide_banner", "-ss", f"{max(a, 0):.3f}", "-t", f"{b - a:.3f}", "-i", video, "-vn", "-ac", "1",
            "-af", "astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-", "-f", "null", "-"])
    ts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", r.stdout)]
    vs = [max(float(x), -90.0) if x not in ("-inf", "nan") else -90.0 for x in re.findall(r"RMS_level=(-?[0-9.]+|-inf|nan)", r.stdout)]
    return [(max(a, 0) + t, v) for t, v in zip(ts, vs)]


def afinar(video, a, b):
    """Ajusta inicio y fin al borde real de la voz: arranca 0.08 s antes de la primera silaba y termina 0.30 s despues de la ultima, nunca a media palabra."""
    def borde(ns, callado):
        for i in range(len(ns) - 2):
            if all((v < piso) == callado for _, v in ns[i:i + 3]): return i
        return None
    na = niveles(video, a - 0.7, a + 1.8); nb = niveles(video, b - 1.2, b + 1.2)
    if not na or not nb: return a, b
    piso = max(v for _, v in na + nb) - 24
    desp = [x for x in na if x[0] >= a]; antes = [x for x in na if x[0] < a][::-1]
    if desp and all(v < piso for _, v in desp[:3]):
        i = borde(desp, False); a2 = desp[i][0] - 0.08 if i is not None else a
    else:
        i = borde(antes, True); a2 = antes[i][0] if i is not None else a
    desp = [x for x in nb if x[0] >= b]; antes = [x for x in nb if x[0] < b][::-1]
    if antes and all(v < piso for _, v in antes[:3]):
        i = borde(antes, False); b2 = min(b, antes[i][0] + 0.32) if i is not None else b
    else:
        i = borde(desp, True); b2 = desp[i][0] + 0.30 if i is not None else b
    return round(max(a2, 0), 3), round(b2, 3)


def segmentar(video, tramos, quitar=True):
    """Parte cada tramo en pedazos sin los silencios largos (deja 0.35 s despues de la voz y 0.25 s antes de la siguiente)."""
    segs = []
    for a, b in tramos:
        t = a
        if quitar:
            for s, e in silencios(video, a, b):
                if s > t + 0.6 and e < b - 0.3 and (e - 0.25) - (s + 0.35) > 0.8:
                    segs.append((t, s + 0.35)); t = e - 0.25
        segs.append((t, b))
    return [(x, y) for x, y in segs if y - x > 0.3]


def _ffmpeg_filtro(ins, guion, resto):
    """Corre ffmpeg con el filtro en archivo. Las versiones nuevas usan -/filter_complex y las viejas -filter_complex_script."""
    for op in ("-/filter_complex", "-filter_complex_script"):
        r = sh(NICE + ["ffmpeg", "-y", "-loglevel", "error"] + ins + [op, guion] + resto)
        if r.returncode == 0 or not re.search(r"Unrecognized option|Option not found|filter_complex_script|Error splitting the argument", r.stderr): return r
    return r


def hacer(video, tramos, titulo, salida, logo=None, cierre=None, tope_der=None, solo=None, quitar_silencios=True, words=None):
    """tramos = [(ini, fin), ...] en segundos del video original; se pegan en ese orden (el primero es el arranque)."""
    video = pathlib.Path(video); salida = pathlib.Path(salida); salida.parent.mkdir(parents=True, exist_ok=True)
    VW, VH = dims(video); tope = int(tope_der * VW / 1920) if tope_der else None
    wc = min(int(VH * W / H) // 2 * 2, VW // 2 * 2)
    if words is None:
        cache = video.with_suffix(".palabras.json")
        if cache.exists(): words = json.loads(cache.read_text(encoding="utf-8"))
        else:
            motor = _motor(); words = []
            for a, b in tramos: words += palabras_rango(video, max(a - 1.5, 0), b + 1.5, motor)
    tramos = [afinar(video, a, b) for a, b in tramos]
    segs = segmentar(video, tramos, quitar_silencios)
    if solo:
        out, t = [], 0.0
        for x, y in segs:
            if t >= solo: break
            y = min(y, x + solo - t); out.append((x, y)); t += y - x
        segs = out
    dur = sum(y - x for x, y in segs)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = pathlib.Path(tmp); ws, T, saltos, ntomas, sin_cara, niv, partes, ins = [], 0.0, 0, 0, 0, [], [], []
        for i, (x, y) in enumerate(segs):
            tomas, extra, nc = plan_recorte(video, x, y - x, wc, tmp, tope); saltos += extra; ntomas += len(tomas); sin_cara += nc == 0
            d = y - x; ins += ["-ss", f"{x:.3f}", "-t", f"{d:.3f}", "-i", video]
            partes.append(f"[{i}:v]crop={wc}:{VH}:'{expr(tomas)}':0,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4:5:5:0.0,fps=30,setsar=1[v{i}];"
                          f"[{i}:a]aresample=48000,afade=t=in:d=0.03,afade=t=out:st={max(d - 0.03, 0):.3f}:d=0.03[a{i}]")
            niv += [(t - x + T, v) for t, v in niveles(video, x, y)]
            for w in words:
                if x <= w["s"] < y:
                    t = limpia(w["w"])
                    if t: ws.append({"w": t.upper(), "s": w["s"] - x + T, "e": min(w["e"], y) - x + T, "corte": bool(re.search(r"[.?!,;:]$", w["w"].strip()))})
            T += d
        n = len(segs)
        f = ";".join(partes) + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vc][ac];"
        tit = tmp / "titulo.png"; png_titulo(titulo, tit); subs, textos = video_subs(ws, dur, TITULO_SEG, tmp, niv)
        ins += ["-i", tit, "-i", subs]; base = "[vc]"
        if logo:
            ins += ["-i", logo]; f += f"[{n + 2}:v]scale=400:-1[lg];{base}[lg]overlay={(W - 400) // 2}:{int(H * 0.885)}[l];"; base = "[l]"
        f += (f"{base}[{n}:v]overlay=0:0:enable='lt(t,{TITULO_SEG})'[t];"
              f"[t][{n + 1}:v]overlay=0:{int(H * 0.684 - SUB_ALTO / 2)}:eof_action=pass,format=yuv420p[vm];")
        f += "[ac]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[am]"
        if cierre:
            k = ins.count("-i"); ins += ["-i", cierre]
            f += (f";[{k}:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,setsar=1[vo];"
                  f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo[ao];[vm][am][vo][ao]concat=n=2:v=1:a=1[v][a]")
            mapa = ["-map", "[v]", "-map", "[a]"]
        else:
            mapa = ["-map", "[vm]", "-map", "[am]"]
        guion = tmp / "filtro.txt"; guion.write_text(f, encoding="utf-8")
        r = _ffmpeg_filtro(ins, guion, mapa + ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", salida])
        if r.returncode != 0: raise RuntimeError(r.stderr[-900:])
    usadas = [w for w in words if any(x <= w["s"] < y for x, y in segs)]
    salida.with_suffix(".palabras.json").write_text(json.dumps(usadas, ensure_ascii=False, indent=0), encoding="utf-8")   # para corregir y rehacer con --palabras
    info = {"salida": str(salida), "palabras": str(salida.with_suffix(".palabras.json")), "duracion": round(duracion(salida), 2), "pedazos": n, "tomas": ntomas, "saltos_de_cara": saltos,
            "pedazos_sin_cara": sin_cara, "subtitulos": textos}
    return info


def revisar(reel):
    """Hoja de cuadros para revisar el reel: titular, cortes repartidos y final."""
    from PIL import Image
    reel = pathlib.Path(reel); d = duracion(reel); ts = [0.3, 2.5, 4.6, 5.6] + [5.6 + (d - 7.5) * i / 11 for i in range(1, 11)] + [max(d - 1.0, 0)]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        ims = []
        for i, t in enumerate(t for t in ts if 0 <= t < d):
            p = pathlib.Path(tmp) / f"{i:02d}.jpg"
            sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", reel, "-frames:v", "1", "-vf", "scale=360:-2", "-q:v", "3", p])
            if p.exists():
                with Image.open(p) as im: ims.append(im.convert("RGB"))
        if not ims: sys.exit("no se pudieron sacar cuadros")
        w, h = ims[0].size; cols = 5; filas = -(-len(ims) // cols); hoja = Image.new("RGB", (w * cols, h * filas), (20, 20, 20))
        for i, im in enumerate(ims): hoja.paste(im, ((i % cols) * w, (i // cols) * h))
        sal = reel.with_suffix(".revision.jpg"); hoja.save(sal, quality=88)
    print("hoja de revision:", sal); return sal


if __name__ == "__main__":
    for flujo in (sys.stdout, sys.stderr):          # consola de Windows: que no truene con acentos
        try: flujo.reconfigure(encoding="utf-8", errors="replace")
        except Exception: pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("transcribir"); p.add_argument("video"); p.add_argument("--desde", type=float); p.add_argument("--hasta", type=float)
    p = sub.add_parser("hacer"); p.add_argument("video"); p.add_argument("--titulo", required=True); p.add_argument("--tramos", nargs="+", required=True)
    p.add_argument("--salida", required=True); p.add_argument("--logo"); p.add_argument("--cierre"); p.add_argument("--alto", type=int, default=1350, choices=[1350, 1920])
    p.add_argument("--tope-der", type=int); p.add_argument("--solo", type=float); p.add_argument("--dejar-silencios", action="store_true"); p.add_argument("--palabras")
    p = sub.add_parser("revisar"); p.add_argument("reel")
    a = ap.parse_args()
    if a.cmd == "transcribir": transcribir(a.video, a.desde, a.hasta)
    elif a.cmd == "revisar": revisar(a.reel)
    else:
        H = a.alto
        tramos = [tuple(float(x) for x in t.split("-")) for t in a.tramos]
        words = json.loads(pathlib.Path(a.palabras).read_text(encoding="utf-8")) if a.palabras else None
        info = hacer(a.video, tramos, a.titulo, a.salida, logo=a.logo, cierre=a.cierre, tope_der=a.tope_der, solo=a.solo, quitar_silencios=not a.dejar_silencios, words=words)
        print(json.dumps(info, ensure_ascii=False, indent=1))
```
