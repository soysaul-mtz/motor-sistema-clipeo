# Formato de edición de los videos

Así se editan los recortes de podcast que se publican en las dos páginas. Hay dos formatos. Los cuadros de ejemplo están en la carpeta `ejemplos/`.

Este archivo describe el formato con sus medidas para poder replicarlo. No incluye el programa que lo arma, ni el logo, ni la tarjeta final.

## Los dos formatos

| | Video cuadrado con franja | Reel vertical |
|---|---|---|
| Para qué | El largo, el que más minutos deja | El corto, para alcance |
| Duración | 3 a 7 minutos | 40 segundos a 2 minutos |
| Tamaño del lienzo | 1080 × 1350 | 1080 × 1350 |
| Titular | En una franja blanca arriba, todo el video | Sobre el video, los primeros 5 segundos |
| Subtítulos | No lleva | Sí, de 1 a 3 palabras |
| Logo | No lleva | «Sinergéticos Podcast» abajo |
| Ejemplo | `ejemplos/video_cuadrado.jpg` | `ejemplos/reel_titulo.jpg`, `ejemplos/reel_subtitulos.jpg` |

Los dos cierran con una tarjeta de 3.6 segundos: «Escucha el episodio completo en YouTube / Spotify» (`ejemplos/tarjeta_final.jpg`).

## Video cuadrado con franja

- **Franja:** blanca, 227 px de alto, pegada arriba, fija todo el video.
- **Titular en la franja:** Impact en mayúsculas, ensanchada 12 % a lo ancho, casi negra (12, 12, 12). Tamaño 72 px; si no cabe baja de 3 en 3 hasta 48. Ocupa como máximo el 90 % del ancho. Dos líneas lo más parejas posible; con 3 palabras o menos, una línea. Centrado.
- **Parte en rojo:** las 2 a 4 palabras que cargan la afirmación, en rojo (232, 17, 26). No se parte en dos líneas.
- **Video:** debajo de la franja, 1080 × 1123, recortado del original horizontal y centrado en la cara de quien habla.

## Reel vertical

- **Video:** a cuadro completo, 1080 × 1350, centrado en la cara de quien habla.
- **Titular:** Bebas Neue en mayúsculas, blanca, con el trazo un poco más delgado que el de fábrica y contorno negro suave. De 100 a 150 px. Dos o tres líneas que no pasen del 70 % del ancho. Centro vertical al 67.5 % del alto. Se ve los primeros 5 segundos y desaparece.
- **Subtítulos:** empiezan cuando se va el titular. Montserrat Bold en mayúsculas, blanca con contorno negro, 50 px (baja hasta 34 si no cabe en el 84 % del ancho). Una sola línea, de 1 a 3 palabras y máximo 18 letras. Centro vertical al 68.4 % del alto. Sin puntos ni comas al final.
- **Cuándo cambia el subtítulo:** al llegar a 3 palabras, al pasar de 18 letras, cuando hay una pausa de más de medio segundo o cuando la frase termina en signo de puntuación. Cada subtítulo aparece cuando de verdad empieza la voz y se queda hasta 0.35 segundos después de la última palabra.
- **Logo:** 400 px de ancho, centrado, a 1195 px desde arriba, todo el video.

## Encuadre

- Se detecta cada cambio de cámara y la cara de quien habla en cada toma.
- En cada toma el recorte se centra en la cara. Dentro de una misma toma el recorte no se mueve.
- Si el original trae una marca de agua en una orilla, el recorte la deja fuera.

## Corte

- **El arranque manda.** Los primeros 10 a 20 segundos son la parte más polémica del tramo, aunque en la plática venga después. Luego sigue el video en su orden. La pregunta del entrevistador entra solo si el video no se entiende sin ella.
- Cada corte empieza 0.08 segundos antes de la primera sílaba y termina 0.30 segundos después de la última. Nunca a media palabra.
- Los silencios de más de 1.6 segundos se quitan, dejando 0.35 segundos después de la voz y 0.25 antes de la siguiente.
- En cada unión, el audio entra y sale con un desvanecido de 0.03 segundos para que no truene.
- Un tramo que arranca lento o es muy técnico se recorta a su parte concreta.
- No se repiten tramos que ya se publicaron de ese episodio.

## Audio y salida

- Volumen parejo a −14 LUFS, con picos a −1.5 dB.
- 30 cuadros por segundo, H.264, audio AAC a 192 kbps.
- Sin música de fondo.

## Palabras delicadas

- Escritas en el titular o en los subtítulos: camufladas con números o asteriscos (R*B4RON).
- Dichas en voz alta (abuso, violación): se silencia el audio de esa palabra y se pixelea la boca mientras se dice.

## Revisión antes de entregar

- Ver los cuadros de cada corte: la cara centrada y ningún salto de encuadre dentro de una toma.
- Escuchar el arranque y el final: que no empiece ni termine a media palabra.
- Leer los subtítulos contra lo que se dice: nombres propios y la palabra «Sinergéticos» bien escritos.
- Confirmar que el titular se lee completo y que la parte en rojo es la correcta.
