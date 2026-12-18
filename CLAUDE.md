# Motor sistema Clipeo — instrucciones para Claude

Sistema para editar con IA los podcasts de Jorge Serratos. El dueño es Saúl; quien te habla puede ser otra persona de su equipo. Habla siempre en español, con palabras simples y respuestas cortas.

El repositorio va en dos mitades. **Antes de trabajar en una, lee su `CLAUDE.md` y su `CONOCIMIENTO.md` completos**: son la memoria del proyecto.

| Si te piden… | Ve a | Lee primero |
|---|---|---|
| Clips, reels, largos ligeros, títulos, publicar en Facebook, datos de las páginas | `contenido-corto-facebook/` | `contenido-corto-facebook/CLAUDE.md` y `CONOCIMIENTO.md` |
| La intro del podcast, los mejores momentos del episodio largo, datos del canal de YouTube | `contenido-largo-youtube/` | `contenido-largo-youtube/CLAUDE.md` y `CONOCIMIENTO.md` |

Las dos mitades se alimentan: los momentos donde la gente regresa en YouTube (los picos de la curva) son candidatos a clip en Facebook, y los cortes que más pagaron en Facebook son candidatos a abrir la intro.

## Común a las dos mitades

- Los datos grandes vienen en `.json.gz`. Si falta alguno, corre `python3 descomprimir.py` en la raíz.
- El Python del entorno está en la raíz: `.venv/bin/python` (lo crea `./instalar.sh`; `verificar.py` dice si algo falta).
- **No publiques, borres ni cambies nada en las páginas de Facebook ni en el canal de YouTube sin que Saúl lo pida en ese momento.**
- Las llaves van solo en el Llavero de la Mac. Nunca las imprimas, las escribas en un archivo ni las pongas en el chat. Si una llave pasa por el chat o por una captura, pide que la cambien.
- Renders y transcripciones con Whisper: **uno a la vez** y con prioridad baja (`nice -n 15`).
- Los datos de un video publicado se leen a las 48 h y a los 7 días, no antes.

## A dónde va esto

Saúl quiere que al subir un podcast grabado a una carpeta de Drive, el sistema lo detecte y proponga solo la intro del episodio largo y los clips que más pagan, para que una persona solo revise. Esa detección automática todavía no existe: hoy cada paso se corre a mano. Si te piden construirla, las piezas ya están en las dos mitades.

## Lo que no está probado

- La instalación se probó en la Mac de Saúl, con sus programas ya puestos. En una Mac limpia puede faltar algo: dilo tal cual y arréglalo.
- `contenido-corto-facebook/estilo-reel/reel.py` nunca se ha corrido en Windows.
