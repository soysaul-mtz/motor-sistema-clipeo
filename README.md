# Motor sistema Clipeo

Todo lo necesario para editar con IA los podcasts de Jorge Serratos, en una sola carpeta. Va en dos mitades:

| Mitad | Para qué | Dónde paga |
|---|---|---|
| [`contenido-corto-facebook/`](contenido-corto-facebook/) | Sacar clips, reels y largos ligeros de cada podcast | Facebook (páginas Jorge Serratos y Sinergéticos 1+1=3) |
| [`contenido-largo-youtube/`](contenido-largo-youtube/) | Decidir la intro y los mejores momentos del podcast completo | YouTube (canal Jorge Serratos) |

Cada mitad trae tres cosas: **los datos** (qué se publicó y cómo le fue), **los programas** y **lo aprendido** (`CONOCIMIENTO.md`).

A dónde va esto: que al subir un podcast grabado a una carpeta de Drive, el sistema lo detecte, lo transcriba y, con toda esta información, proponga la intro del episodio largo y los clips que más pagan, listos para que una persona los revise. Hoy cada parte se corre a mano con Claude Code; la detección automática todavía no está hecha.

Está hecho para usarse con Claude Code: tú le pides las cosas en español y Claude corre los programas.

## Instalarlo

Necesitas una Mac con chip Apple (M1 o más nuevo), Homebrew y Claude Code. Abre Claude Code y pégale el mensaje de instalación que te pasaron. A mano sería:

```bash
mkdir -p ~/Proyectos
git clone https://github.com/soysaul-mtz/motor-sistema-clipeo.git ~/Proyectos/motor-sistema-clipeo
cd ~/Proyectos/motor-sistema-clipeo
./instalar.sh
```

Al final debe decir `TODO BIEN`. La primera transcripción baja el modelo de voz (~1.6 GB).

En Windows solo sirven los datos, los informes y `contenido-corto-facebook/estilo-reel/` (el reel vertical en un solo archivo, nunca probado en Windows). El clipper completo es de Mac.

## Contenido corto (Facebook)

| Carpeta | Qué es |
|---|---|
| `CONOCIMIENTO.md` | Lo aprendido, en 11 puntos. Empieza aquí. |
| `informes/` | Los 8 informes completos. El vigente es el 7; corrige al 4 y al 6. |
| `meta/` | Datos de Facebook de las dos páginas y los programas que los bajan y analizan. |
| `meta/panel/` | Cómo leer la ganancia por video en el panel de Meta, y la lectura del 10 dic 2026. |
| `datos/`, `analisis/`, `ganchos/` | Las hojas de virales 2025, su análisis y 120 arranques transcritos (80 que ganaron, 40 que no). |
| `youtube/` | Transcripción y ficha de 20 podcasts, y su orden por potencial en Facebook. |
| `clipper/` | El motor: formatos CLIP, REEL y LARGO ligero. Trae dos episodios trabajados de ejemplo (`555/` y `562/`). |
| `estilo-reel/` | El formato REEL en un solo archivo, para Mac y Windows. |
| `contenido/` | Paquete de datos de titulares y la guía del estilo reel. |

## Contenido largo (YouTube)

| Archivo o carpeta | Qué es |
|---|---|
| `CONOCIMIENTO.md` | Lo aprendido de las intros y de los mejores momentos. Empieza aquí. |
| `datos/<canal>/videos.json` | Todos los videos públicos del canal: título, fecha, duración, vistas. |
| `datos/<canal>/metricas.json` | Por video: vistas, minutos vistos, porcentaje visto y suscriptores ganados. |
| `datos/<canal>/retencion.json` y `retencion_org.json` | Curva de retención de cada video largo (100 puntos): de todo el público y solo del orgánico. |
| `datos/<canal>/transcripciones/` | Texto con tiempos de cada podcast. |
| `datos/<canal>/intros.json` | La medición de la intro de cada podcast. |
| `conectar.py`, `bajar_canal.py`, `subtitulos.py`, `intros.py` | Conectar un canal, bajar sus datos, bajar transcripciones y medir intros. |

## Qué NO trae

- **Videos.** Ni los podcasts, ni los clips terminados, ni los ejemplos de referencia. Los podcasts se bajan de YouTube.
- **Llaves.** Ni de Facebook, ni de YouTube, ni de Zernio. Sin ellas se puede clipear y leer todos los datos que ya vienen; lo único que no se puede es bajar datos nuevos ni publicar. Las llaves las da Saúl, si decide darlas, y van en el Llavero de la Mac.
- **Videos privados u ocultos del canal.** De YouTube solo vienen los públicos.
- **El ingreso por video de YouTube y el detalle de publicidad pagada.** Se quedan en la computadora de Saúl.
- **El programa que subía videos por la API directa de Meta.** Lo subido así no se distribuyó. Se publica a mano o por Zernio (`contenido-corto-facebook/clipper/publicar_zernio.py`, necesita la llave de Zernio de Saúl).

## Reglas

- Nada se publica sin el visto bueno de Saúl.
- Cada video se publica una sola vez: a mano o por Zernio, nunca por la API directa de Meta.
- Poco volumen y solo material nuevo: las páginas se recuperaron de una restricción y no se arriesgan con contenido repetido.
- No se borra nada de las páginas ni del canal sin su permiso.
- El canal de YouTube se conecta solo para leer. Ningún programa de aquí sube, cambia o borra videos del canal.
