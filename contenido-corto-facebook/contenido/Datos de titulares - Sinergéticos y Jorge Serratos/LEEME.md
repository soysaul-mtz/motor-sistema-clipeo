# Datos de titulares: Sinergéticos y Jorge Serratos (Facebook)

Este paquete trae el historial de videos de dos páginas de Facebook con el titular de cada video y lo que rindió. Sirve para escribir y calificar titulares nuevos con base en lo que ya se publicó, en vez de adivinar.

Empieza por este archivo y sigue con `METODO.md`. Aquí está qué trae cada archivo, cómo leer los números, qué límites tienen y lo que ya se ve en los datos.

## Las dos páginas

- **Jorge Serratos**: página personal del conductor del podcast. Publica frases suyas y recortes de sus entrevistas.
- **Sinergéticos 1+1=3**: página del podcast. Publica recortes de los episodios, con el invitado como protagonista.

Las dos tienen entre 3 y 7 millones de seguidores y publican en español, sobre todo para México. Los temas se repiten en ambas: dinero, pareja, hijos, salud, fe, historias de vida.

## Archivos

| archivo | qué trae | cómo usarlo |
|---|---|---|
| `METODO.md` | Cómo se escribe un titular paso a paso, las reglas de forma y un antes y después real con las correcciones del equipo. | Leerlo completo antes de proponer titulares. |
| `FORMATO.md` y carpeta `ejemplos/` | Cómo se editan los videos: los dos formatos con sus medidas, tipografías, reglas de corte y cuatro cuadros de ejemplo. | Leerlo si se van a editar videos o para saber dónde y cómo se ve el titular. |
| `tablas.md` | Resumen por página: cómo rinden los titulares según su arranque, tema, largo, palabras que usan y duración del video. | Leerlo completo; es corto. |
| `sinergeticos_mejores_y_peores.md` y `jorge_serratos_mejores_y_peores.md` | Listas de titulares reales: los 200 mejores reels, los 200 mejores videos normales, los 150 con más vistas, los mejores de 2025 y 2026, los titulares que se publicaron varias veces y una muestra de los que quedaron abajo. | Leerlos como ejemplos. Son la mejor referencia de tono y de qué funciona. |
| `sinergeticos_videos.csv` (11,232 filas) y `jorge_serratos_videos.csv` (30,751 filas) | Un video por fila, con su titular y todas sus medidas. | Para análisis con código. Son demasiado grandes para leerlos de corrido. |

## Columnas de los CSV

| columna | significado |
|---|---|
| `fecha`, `hora_utc` | Día y hora de publicación en hora universal. México va 6 horas atrás. |
| `tipo` | `reel` o `clip` (video normal). Desde 2026 Facebook lista casi todo como reel aunque dure 7 minutos; para separar corto de largo usa `duracion_s`. |
| `duracion_s` | Duración del video en segundos. |
| `titulo` | Primera línea del texto con el que se publicó el video, sin hashtags. Es el titular. |
| `vistas` | Reproducciones del video. |
| `veces_la_mediana_del_mes` | Vistas del video divididas entre la mediana de los videos del mismo tipo publicados ese mes en la misma página. 1 = un video normal de su mes; 10 = diez veces lo normal. **Es la medida para comparar titulares de épocas distintas.** |
| `minutos_vistos` | Minutos totales que la gente vio el video. |
| `seg_promedio_visto` | Segundos que lo vio cada persona en promedio. |
| `retencion_3s`, `retencion_10s`, `retencion_30s` | Porcentaje de quienes lo empezaron que seguían viéndolo en ese segundo. |
| `compartidos`, `comentarios`, `reacciones` | Conteos. |
| `seguidores_ganados` | Seguidores que dejó el video. Solo viene en reels. |
| `tema` | Tema asignado por palabras clave del titular. Es grueso: la mitad cae en «Otro». Se puede reclasificar mejor leyendo el titular. |
| `arranque` | Cómo empieza el titular, también por reglas: afirmación tajante, prohibición o advertencia, pregunta, número o lista, pobre contra rico, confesión en primera persona, revelación. |
| `resubida` | `si` cuando ese mismo texto ya se había publicado antes en la página. |
| `id` | Identificador del video en Facebook. |

## Límites de los datos

- **Fecha de corte: 24 de noviembre de 2026.** Los videos de la última semana (18 al 24 de noviembre) todavía no terminaban de juntar vistas; en estas páginas un video lleva cerca del 70 % de sus vistas a los 2 días y ya casi no se mueve después de 7.
- **Las vistas en bruto no se comparan entre épocas.** El alcance de las páginas cambió mucho de un año a otro (ver «Nivel de vistas por etapa» en `tablas.md`). Desde agosto de 2026 las dos páginas publican mucho menos, y en Sinergéticos la mediana de vistas bajó a unas 3,200 por video. Compara siempre con `veces_la_mediana_del_mes`.
- **Sinergéticos tiene pocos videos en 2025** (295 en todo el año), así que para ese año la referencia es Jorge Serratos.
- **El titular no explica todo.** El tema, el invitado, la duración y el arranque del video pesan igual o más. Las tablas muestran relación, no causa. La sección «Titulares probados varias veces» es la que mejor separa el titular de la suerte, porque es el mismo texto publicado en fechas distintas.
- **Videos con menos de 300 vistas**: casi siempre son videos ocultos o borrados, no titulares malos. No los uses como ejemplo de fracaso.
- **Palabras camufladas**: algunos titulares escriben palabras delicadas con números o asteriscos (R*B4RON, c4ncer) para que Facebook no les baje el alcance. Es a propósito.
- No se incluyen datos de dinero ni de anuncios.

## Quién ve estos videos

Las dos páginas tienen casi el mismo público:

- 60 % mujeres y 40 % hombres.
- De 35 a 64 años son el 67 %. El grupo más grande son mujeres de 45 a 54.
- México 56 % del tiempo visto, Estados Unidos 13 %, Colombia 7 %, Perú 5 %, Argentina 4 %.
- Por tema: dinero lo ven más hombres (58 %); hijos, mujeres (76 %); historias de vida, mujeres (82 %); fe, mujeres (71 %); salud, mujeres (63 %) y mayores de 45.

Un titular para estas páginas se escribe para una mujer mexicana de 35 a 64 años, salvo que el tema sea dinero.

## Lo que ya se ve en los datos

Los números son de la primera vez que se publicó cada titular. «Mediana» quiere decir veces la mediana del mes; «pasan 10×» es el porcentaje de videos que hicieron diez veces lo normal de su mes.

1. **Pobre contra rico es el arranque que más rinde.** Titulares con «pobre», «rico» o «millonario»: mediana 2.03 en Sinergéticos y 1.38 en Jorge Serratos, contra 0.95 y 0.90 del resto. Pasan 10× el 25.8 % y el 18.4 %.
2. **Nombrar a quién le hablas sube el resultado.** «Mujer, hombre, esposo, pareja»: mediana 1.44 y 1.56. «Hijos»: 1.26 y 1.45. El resto queda en 0.9.
3. **Un número ayuda.** Mediana 1.19 y 1.18, y es el arranque con más videos arriba del millón (3.6 % en las dos páginas).
4. **La pregunta rinde menos que la afirmación.** Con signo de interrogación: mediana 0.89 y 0.81 contra 0.98 y 0.93 sin él. En Jorge Serratos pasan 10× el 7.4 % de las preguntas contra el 11.4 % del resto.
5. **Las muletillas de misterio no suman.** «La verdad», «el secreto», «la clave», «nadie», «todos», «siempre»: mismo resultado que no usarlas.
6. **El emoji no ayuda a pegar fuerte.** En Jorge Serratos pasan 10× el 7.3 % con emoji contra el 11.4 % sin emoji.
7. **Muy corto rinde menos.** Titulares de 4 a 6 palabras: mediana 0.90 y 0.84. De 7 a 14 palabras: entre 0.95 y 1.03. La diferencia es pequeña.
8. **Tema.** Pareja e infidelidad va primero en las dos páginas (mediana 1.46 y 1.56). Luego hijos. Dinero rinde mejor en Sinergéticos (1.23) que en Jorge Serratos (1.00).
9. **Duración.** Los videos de más de 5 minutos son pocos pero son los que más rinden contra su mes (mediana 1.77 y 2.27; un tercio pasa 10×). Los reels de menos de 20 segundos son los cortos que más pasan del millón (3.2 % y 3.6 %).

Las tablas completas, con el número de videos detrás de cada dato, están en `tablas.md`.

## Tanda más reciente (no está en los CSV)

Recortes de un episodio sobre fe, publicados en Sinergéticos el 2 de diciembre de 2026. Vistas a los dos días. Esa semana un video normal de la página traía unas 2,000 vistas.

| titular | formato | duración | vistas |
|---|---|---|---|
| La prueba más grande de que Jesús es Dios | video cuadrado con franja | 351 s | 284,553 |
| Lo que a los curas no les gusta decirte | reel vertical | 59 s | 159,488 |
| ¿Estamos viviendo el fin de los tiempos? | video cuadrado con franja | 348 s | 61,185 |
| Si no perdonas no puedes ser feliz | video cuadrado con franja | 384 s | 53,412 |
| Le pedí 3 cosas a Dios y no me escuchó | video cuadrado con franja | 358 s | 42,450 |
| La ciencia ya demostró que Dios existe | video cuadrado con franja | 419 s | 40,028 |
| Si eres padre, esta es tu única tarea | reel vertical | 83 s | 33,895 |
| Sus enemigos confirmaron los milagros de Jesús | video cuadrado con franja | 220 s | 19,899 |
| La pregunta de la que depende tu alma | reel vertical | 107 s | 15,826 |
| Lo que ninguna otra religión te promete | reel vertical | 44 s | 12,202 |
| ¿Por qué la luz viaja a 300 mil km por segundo? | reel vertical | 103 s | 8,436 |
| Quiero creer en Dios y no puedo | reel vertical | 112 s | 6,792 |

Lo que separó a los de arriba fue la discusión: los tres primeros traen pleito en los comentarios (católicos contra evangélicos, hilos de 44 a 153 respuestas). Los que solo juntaron «amén», el titular técnico (la luz) y los de reflexión personal quedaron abajo. En el video cuadrado, el titular va escrito en una franja blanca arriba durante todo el video; en la cuadrícula del perfil solo se ve el 70 % central de esa franja.

## Criterio del equipo para un titular

Reglas que el equipo ya usa al aprobar titulares:

- Afirmación directa, que tome postura («La ciencia ya demostró que Dios existe»).
- No regalar la respuesta: que haya que ver el video para saberla («Lo que a los curas no les gusta decirte»).
- Nada que suene técnico ni de reporte («La evidencia más contundente…» se rechazó).
- Prohibidas las frases gastadas del tipo «lo que casi nadie sabe».
- Que le hable a alguien concreto («Si eres padre, esta es tu única tarea»).

## Cómo trabajar con esto

- Antes de proponer un titular, busca en las listas titulares parecidos y cita el suyo con su número. Si no hay parecido, dilo.
- Da cada dato con cuántos videos lo respaldan. Menos de 30 videos no alcanza para sacar una regla.
- No inventes cifras que no estén en estos archivos.
- Para un tema o invitado nuevo, filtra el CSV por palabras del tema y revisa qué titulares de ese tema pasaron 10× y cuáles quedaron abajo de 0.33×.
