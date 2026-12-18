# Contenido corto (Facebook) — instrucciones para Claude

Esta es la mitad de contenido corto del repositorio. **Todas las rutas de este archivo parten de esta carpeta (`contenido-corto-facebook/`).** Lo del podcast largo y las intros está en `../contenido-largo-youtube/`.

Sistema para clipear los podcasts de Jorge Serratos y monetizarlos en dos páginas de Facebook: Jorge Serratos (id 116448309978756) y Sinergéticos 1+1=3 (id 112343994446588). Reúne los datos de las páginas, el motor de clipeo y lo aprendido. El dueño es Saúl; quien te habla puede ser otra persona de su equipo.

Habla siempre en español, con palabras simples y respuestas cortas.

## Antes de cualquier cosa

1. Lee `CONOCIMIENTO.md` completo. Es la memoria del proyecto: no propongas cortes, títulos ni duraciones sin haberlo leído.
2. Si falta `meta/todo_norm.json`, corre `python3 ../descomprimir.py` (los datos grandes vienen en `.json.gz`).
3. Usa siempre el Python del entorno, que está en la raíz del repositorio: `../.venv/bin/python`.

## Reglas que no se rompen

- **No publiques, borres ni cambies nada en las páginas de Facebook sin que Saúl lo pida en ese momento.** Cuando lo pide, se publica por Zernio con `clipper/publicar_zernio.py` (llave `zernio-api-key-3` en el Llavero): primero un solo video para comprobar que corre, después el resto programado. Nunca por la API directa de Meta: lo subido así no se distribuyó (ver CONOCIMIENTO, punto 7).
- Las llaves van solo en el Llavero de la Mac. Nunca las imprimas, las escribas en un archivo ni las pongas en el chat. Si hace falta guardar una, que la persona la copie y tú la pases del portapapeles al Llavero sin mostrarla.
- El panel de Meta se lee solo en modo lectura, despacio, y solo pantallas de estadísticas. Si pide contraseña o verificación, detente y que lo haga la persona. Nunca des esa sesión a servicios de terceros.
- Renders y transcripciones: **uno a la vez** y con prioridad baja (`nice -n 15`).
- Sin música en los videos, salvo que lo pidan.
- Los datos de un video publicado se leen a las 48 h y a los 7 días, no antes.

## Mapa

- `meta/` — datos y análisis de Facebook. **Los programas se corren desde dentro de `meta/`** (escriben en la carpeta actual).
  - `js_todo_norm.json` (33,652 videos de JS) y `todo_norm.json` (11,571 de Sinergéticos): un renglón por video, jun 2023 → 12 dic 2026. Campos: `id, fecha, hora, mes, dur, tipo, titulo, vistas, ms` (milisegundos vistos), `avg, r3, r10, r30` (retención), `comp, coment, reac, tema, patron` y más. Lo publicado hasta el 24 nov 2026 es la foto de ese día; lo del 24 nov al 12 dic se leyó el 13 dic.
  - `ganancias_3_anos.json`: dólares por día de cada página, 2 nov 2023 → 13 dic 2026.
  - `*_videos.json`: lo crudo que devolvió la API (curva de retención completa, países, edades). `linea_tiempo.json`: resumen por mes.
  - `reels/<id>/audio.json` + `retencion_texto.json`: 530 reels transcritos y cruzados con su curva de retención.
  - `panel/`: lectura de ganancia por video en el panel (`ingresos_por_video_20261210.json`) y cómo se hizo (`leer_fichas.py`, `ax.swift`).
  - Análisis listos para volver a correr sin llaves: `linea_tiempo.py`, `etapas.py`, `largos_probados.py`, `paga_por_nicho.py`, `publico.py`, `frases_tipo.py`.
- `informes/` — INFORME-1 a 8. El 7 es el diagnóstico vigente; el 8, el orden de los últimos 20 podcasts.
- `youtube/` — `<id>.txt` (transcripción con tiempos) y `<id>.info.json` (ficha recortada) de 20 podcasts; `ranking.json`, `clips_fb.json`.
- `datos/`, `analisis/`, `ganchos/` — hojas de virales 2025 y 120 arranques transcritos (`ganchos/NNN/texto.json` + `info.json` con ganancia y vistas). Los videos originales no vienen; `analisis/cruzar.py` y `extraer.py` los buscan en una carpeta de Drive que aquí no existe.
- `clipper/` — el motor (solo Mac).
- `estilo-reel/` — `reel.py`, el formato REEL en un archivo (Mac y Windows).
- `contenido/` — paquete de titulares (CSV, tablas, método).

## Cómo se hace una tanda (carpeta `clipper/`, se corre desde ahí)

El flujo completo y sus razones están en CONOCIMIENTO, punto 6. En comandos:

```bash
cd clipper
# 1. bajar el episodio (video y audio aparte, 1080p) con yt-dlp y unir con ffmpeg
# 2. transcribir (tiempo por palabra; reanudable)
nice -n 15 ../../.venv/bin/python transcribir.py "<video.mp4>" <episodio>
# 3. medir qué tramos ya publicó el equipo
../../.venv/bin/python cubierto.py <episodio> "<clip publicado 1.mp4>" "<clip publicado 2.mp4>"
# 4. escribir <episodio>/cortes.json y, si aplica, <episodio>/ajustes.json
# 5. renderizar, revisar y nivelar
nice -n 15 ../../.venv/bin/python tanda_<episodio>.py
../../.venv/bin/python revisar.py "<carpeta de salida>" <episodio>/hojas
../../.venv/bin/python nivelar.py "<carpeta de salida>"
```

- `<episodio>` es una carpeta dentro de `clipper/` (ejemplos: `555`, `562`). Trae `trans.json`, `cortes.json`, `ajustes.json` y los registros de lo ya hecho.
- **Episodio nuevo:** copia `tanda_562.py` (clips y reels) y `tanda_562_largos.py` (largos ligeros) con otro nombre y cambia arriba `V` (ruta del video), `OUT` (carpeta de salida) y la carpeta del episodio. Las rutas que traen son de la computadora de Saúl.
- Formato de `cortes.json`: `cod`, `formato` (`clip` o `reel`), `titulo`, `rojo` (parte del título en rojo), `tramos` (cada uno: frase inicial, segundo aproximado, frase final, segundo aproximado; se pegan en el orden dado, así que el primero puede ser el arranque fuerte) y `arreglos` (frase → frase corregida; `_` une palabras, `∅` oculta una).
- `largos.json` agrega `acento` (parte amarilla del título) y `claves` (frases que se resaltan).
- `ajustes.json`: `tope_der`, `propios` (nombres que llevan mayúscula) y `letreros` (rangos con letrero quemado).
- Motor: `render.py` (`hacer`, formatos clip y reel; `repartir` reparte las palabras por dónde suenan), `ligero.py` (`hacer`, largo ligero), `util.py` (buscar frases en la transcripción). `seco=True` devuelve los subtítulos sin renderizar.
- Publicar: `publicar_zernio.py <episodio> subir | ahora "COD" | programar HH:MM 5 | estado` (lee `<episodio>/publicar.json`, registra en `<episodio>/zernio.json`).
- Otros: `usados.py`, `gancho.py` (arranque fuerte), `censurar.py` (silencia y pixela la boca), `letreros.py`, `metricas_555.py` (necesita llave).
- `bin/personas` es el detector de personas (Apple Vision). Lo compila `../instalar.sh` desde `bin/personas.swift`.
- Antes de entregar: tamaño 1080x1350, −14 LUFS, voz desde el segundo 0, subtítulos comparados contra una segunda transcripción del video terminado, y la franja inferior sin letreros.

## Actualizar los datos de las páginas (necesita llaves)

Los programas leen la llave del Llavero con `security find-generic-password -s <nombre> -w`. Nombres: `meta-page-token-jorgeserratos` y `meta-page-token-sinergeticos-ws` (unos programas viejos piden `meta-page-token-sinergeticos` o `meta-graph-token`). Esta computadora no las trae; solo Saúl puede darlas. Todo lo que hacen estos programas es leer.

```bash
cd meta
../../.venv/bin/python ganancias_3_anos.py                                  # ganancias por día hasta hoy
../../.venv/bin/python descargar_videos.py sinergeticos 2026-12-10 2026-12-31 dic2   # videos nuevos → dic2_videos.json
../../.venv/bin/python descargar_videos.py js 2026-12-10 2026-12-31 dic2             # → js_dic2_videos.json
# agrega 'dic2' a la lista de cargar(...) en linea_tiempo.py y córrelo: rehace *todo_norm.json y linea_tiempo.json
```

Después de `linea_tiempo.py`, los `todo_norm.json` descomprimidos quedan más nuevos que los `.gz`; si se van a guardar en git hay que volver a comprimirlos.

## Lo que no está probado

- La instalación se probó en la Mac de Saúl, con sus programas ya puestos. En una Mac limpia puede faltar algo: dilo tal cual y arréglalo.
- `estilo-reel/reel.py` nunca se ha corrido en Windows.
- El formato LARGO ligero no tiene todavía el visto bueno de Saúl.
