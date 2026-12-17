# Motor sistema Clipeo

Todo lo necesario para sacar clips de los podcasts de Jorge Serratos y que paguen en Facebook, en una sola carpeta:

1. **La información de las dos páginas** (Jorge Serratos y Sinergéticos 1+1=3): todos los videos publicados de junio de 2023 al 12 de diciembre de 2026 con sus números, y lo que ganó cada página día por día.
2. **El motor de clipeo**: los programas que transcriben un podcast, cortan, subtitulan y revisan cada video.
3. **Lo aprendido**: qué paga, qué no, qué duración, qué arranque, qué errores ya se cometieron. Está en `CONOCIMIENTO.md`.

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

En Windows solo sirven los datos, los informes y `estilo-reel/` (el reel vertical en un solo archivo, nunca probado en Windows). El clipper completo es de Mac.

## Qué trae

| Carpeta | Qué es |
|---|---|
| `CONOCIMIENTO.md` | Lo aprendido, en 11 puntos. Empieza aquí. |
| `informes/` | Los 8 informes completos. El vigente es el 7; corrige al 4 y al 6. |
| `meta/` | Datos de Facebook de las dos páginas y los programas que los bajan y analizan. |
| `meta/panel/` | Cómo leer la ganancia por video en el panel de Meta, y la lectura del 10 dic 2026. |
| `datos/`, `analisis/`, `ganchos/` | Las hojas de virales 2025, su análisis y 120 arranques transcritos (80 que ganaron, 40 que no). |
| `youtube/` | Transcripción y ficha de los últimos 20 podcasts, y su orden por potencial en Facebook. |
| `clipper/` | El motor: formatos CLIP, REEL y LARGO ligero. Trae dos episodios trabajados de ejemplo (`555/` y `562/`). |
| `estilo-reel/` | El formato REEL en un solo archivo, para Mac y Windows. |
| `contenido/` | Paquete de datos de titulares y la guía del estilo reel. |

## Qué NO trae

- **Videos.** Ni los podcasts, ni los clips terminados, ni los ejemplos de referencia. Los podcasts se bajan de YouTube.
- **Llaves de Facebook.** Sin ellas se puede clipear y leer todos los datos que ya vienen; lo único que no se puede es bajar datos nuevos de las páginas. Las llaves las da Saúl, si decide darlas, y van en el Llavero de la Mac (ver `CLAUDE.md`).
- **El programa que subía videos por la API directa de Meta.** Lo subido así no se distribuyó. Se publica a mano o por Zernio (`clipper/publicar_zernio.py`, necesita la llave de Zernio de Saúl).

## Reglas de las páginas

- Nada se publica sin el visto bueno de Saúl.
- Cada video se publica una sola vez: a mano o por Zernio, nunca por la API directa de Meta.
- Poco volumen y solo material nuevo: las páginas se recuperaron de una restricción y no se arriesgan con contenido repetido.
- No se borra nada de las páginas sin su permiso.
