# Contenido largo (YouTube) — instrucciones para Claude

Esta es la mitad de contenido largo del repositorio. **Todas las rutas de este archivo parten de esta carpeta (`contenido-largo-youtube/`).** Lo de los clips para Facebook está en `../contenido-corto-facebook/`.

Sirve para decidir, con datos del canal de YouTube de Jorge Serratos (id `UCcm-t4sVAZQes5Mqt5kymEw`, 2 millones de suscriptores), **qué va en la intro de cada podcast y cuáles son sus mejores momentos**.

## Antes de cualquier cosa

1. Lee `CONOCIMIENTO.md` completo. No propongas una intro sin haberlo leído.
2. Si falta `datos/<canal>/videos.json`, corre `python3 ../descomprimir.py`.
3. Los programas se corren desde esta carpeta. Solo usan la biblioteca estándar de Python; `subtitulos.py` necesita además `yt-dlp`.

## Reglas

- **El canal se conecta solo para leer.** Ningún programa de aquí sube, cambia ni borra nada, y no debes escribir uno que lo haga sin que Saúl lo pida en ese momento.
- Las llaves van solo en el Llavero de la Mac: `youtube-oauth-cliente` (la credencial de Google Cloud) y `youtube-oauth` (una entrada por canal; la cuenta es el id del canal). Nunca las imprimas ni las pongas en el chat o en un archivo.
- Aquí solo vienen los videos públicos. Los privados y los ocultos del canal no se publican en el repositorio.
- **El ingreso por video y las vistas que llegaron por publicidad pagada no vienen en este repositorio.** Son datos internos del canal: se quedan en la computadora de Saúl y solo él decide si se comparten. Los programas funcionan sin ellos.

## Qué hay

- `datos/<canal>/videos.json` — todos los videos públicos: `id, titulo, fecha, dur` (segundos), `vistas, likes, comentarios, descripcion, etiquetas, en_vivo, privacidad`.
- `datos/<canal>/metricas.json` — `{id: {views, estimatedMinutesWatched, averageViewDuration, averageViewPercentage, subscribersGained, subscribersLost, likes, comments, shares}}`, de toda la vida del video hasta el día de la descarga (`canal.json` trae la fecha). Al bajarlo de nuevo con llave trae también `estimatedRevenue` (ingreso estimado), que no se publica.
- `datos/<canal>/retencion.json` — curva de cada video de 8 min o más: `{id: [[avance, viendo, relativo], …]}` con 100 puntos. `avance` va de 0.01 a 1.00 (parte del video), `viendo` es la parte del público que ve ese tramo (pasa de 1 si la gente lo repite), `relativo` compara contra videos parecidos de YouTube (0.5 es lo normal).
- `datos/<canal>/retencion_org.json` — la misma curva **solo del público orgánico**. Es la que se usa para comparar: a varios podcasts se les metió publicidad pagada y ese público se va en segundos.
- `datos/<canal>/trafico.json` — **no viene en el repositorio**; lo crea `bajar_canal.py trafico` con llave. `{id: {fuente: [vistas, minutos]}}`: `ADVERTISING` es publicidad pagada; `SUBSCRIBER`, `RELATED_VIDEO` (sugeridos) y `YT_SEARCH` (búsqueda) son las orgánicas grandes.
- `datos/<canal>/transcripciones/<id>.txt` — texto de cada podcast con tiempos (`MMM:SS texto`), de los subtítulos automáticos de YouTube. Trae errores de oído; sirve para ubicar momentos, no para citar textual.
- `datos/<canal>/intros.json` — la medición de la intro de cada podcast de 40 min o más (la arma `intros.py`; los campos están explicados arriba de ese archivo).

## Cómo se usa

```bash
python3 intros.py                 # rehace intros.json y muestra el resumen
python3 intros.py ver <id>        # ficha de un podcast: curva, picos y texto de la intro
```

Para proponer la intro de un episodio nuevo no hace falta el canal: se trabaja con la transcripción del episodio y con las reglas de `CONOCIMIENTO.md`. Si el episodio ya está transcrito para clipear (`../contenido-corto-facebook/clipper/<episodio>/trans.json`), usa esa transcripción, que trae el tiempo de cada palabra.

## Actualizar los datos del canal (necesita llave)

```bash
python3 conectar.py                        # una sola vez: abre el navegador y el dueño del canal da «Permitir»
python3 bajar_canal.py videos              # lista de videos
python3 bajar_canal.py largos              # completa la lista (la de subidas se salta videos en canales grandes)
python3 bajar_canal.py metricas            # métricas de todos
python3 bajar_canal.py retencion           # curvas de todo el público
python3 bajar_canal.py retencion 480 organico   # curvas del público orgánico
python3 bajar_canal.py trafico             # fuentes de tráfico
python3 bajar_canal.py juntar              # une las curvas en retencion.json y retencion_org.json
python3 subtitulos.py                      # transcripciones (yt-dlp, no usa la llave)
python3 intros.py
```

Todo se puede cortar y retomar. Para otro canal: `YT_CANAL=<id del canal> python3 bajar_canal.py …` después de conectarlo.

Cómo se creó la conexión (por si hay que repetirla en otro canal): en Google Cloud se habilitan «YouTube Data API v3» y «YouTube Analytics API», se crea una credencial «ID de cliente de OAuth» de tipo «App de escritorio», se descarga su JSON a Descargas y se corre `conectar.py`, que lo guarda en el Llavero. Los permisos que pide son tres y los tres son de solo ver.

## Límites que hay que saber

- **La curva no es segundo a segundo**: son 100 puntos por video. En un podcast de 70 min cada punto son 42 s. Alcanza para comparar intros entre videos y para ubicar momentos fuertes con medio minuto de margen, no para decidir un corte exacto.
- **El porcentaje de clics de la miniatura no viene por la API.** Solo se ve en YouTube Studio.
- La lista de subidas que da YouTube repite y se salta videos; por eso existe el paso `largos`. Puede faltar algún video corto.
- Las métricas son de toda la vida del video, así que un podcast de la semana pasada trae menos que uno viejo. Para comparar intros se usa la curva, que no depende de cuántas vistas lleva.
