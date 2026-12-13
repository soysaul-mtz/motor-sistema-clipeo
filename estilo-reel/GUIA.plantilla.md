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
{{REEL_PY}}
```
