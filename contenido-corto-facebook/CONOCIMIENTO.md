# Lo aprendido hasta el 17 de diciembre de 2026

Todo lo que se sabe de cómo clipear podcasts de Jorge Serratos para que paguen en Facebook, sacado de los datos de las dos páginas y de dos tandas reales. Léelo completo antes de proponer un solo corte. Cada dato dice de dónde salió; los informes completos están en `informes/`.

Las dos páginas:

| Página | Id en Meta | Seguidores | Dirección |
|---|---|---|---|
| Jorge Serratos (JS) | 116448309978756 | ~7.0 M | facebook.com/JorgeSerratosF |
| Sinergéticos 1+1=3 (SIN) | 112343994446588 | ~3.3 M | facebook.com/Sinergeticos |

Canal de YouTube de donde salen los podcasts: youtube.com/@jorgeserratos.

## 1. Cómo paga Facebook

- **Paga por minutos vistos, no por vistas.** Cerca de 0.20 dólares por cada mil minutos, estable tres años en las dos páginas. 15 mil dólares al mes son unos 75 millones de minutos. (`informes/INFORME-7`, `meta/linea_tiempo.py`.)
- La paga por mil minutos casi no cambia por tema (fe, hijos, pareja y salud dentro de ±10 %); cambia más por mes (JS 2026: 0.12 en julio, 0.40 en octubre). **El dinero lo decide cuántos minutos junta el video.** (`meta/paga_por_nicho.py`.)
- El pico de mayo–agosto 2024 (JS 30 mil dólares en junio) fue 59 M de minutos al mes con pago doble (0.36). El pago doble venía de un programa viejo de anuncios a media reproducción y no se repite. 58 videos de 8–12 min dieron el 26 % de los minutos: eran **el mismo clip que ya había sido viral en corto, extendido** (arranca igual y sigue ~10 min más de la conversación, tramo continuo).
- 2025 vivió de resubidas (55–59 % de los minutos). Ya no funciona: la tasa de volver a ser viral bajó de 44 % a 18 %, y en 2026 los largos de tema nuevo rinden 4 veces más que los repetidos. **Se reutiliza el ángulo, no el archivo.**
- Un viral no levanta lo que ya estaba subido; sí lo que se sube 5–10 días después.
- Las palabras camufladas con números (alcoh0l) no frenan el alcance.
- **Dos niveles de pago por video** (leído en el panel el 10 dic 2026, `meta/panel/ingresos_por_video_20261210.json`): nivel normal 0.17–0.30 por mil minutos (los videos del equipo de 131 s o más) y nivel bajo 0.045–0.063 (los reels cortos de 53–79 s **y 11 de los 12 videos de nuestra primera tanda**, incluidos clips de 220–384 s). La causa no se sabe. Descartado: tema, tamaño, duración sola, país, sexo, origen de los minutos, estado de monetización y derechos de autor. Sospechas sin probar: las 12 copias idénticas que se subieron por la API y quedaron ocultas, o algo de nuestra edición. Para aislarlo: cambiar una sola cosa por tanda.
- La ganancia por video no sale por la API; solo se ve en el panel de Meta con sesión de administrador (`meta/panel/`).

## 2. Qué junta minutos

- **Los clips largos.** En Sinergéticos (oct–dic 2026) casi todo lo que junta minutos dura más de 3 min. Del podcast #555, los 6 largos del equipo (6–9 min) hicieron de 318 mil a 2.3 M de vistas y los 8 cortos se quedaron en ~13 mil.
- Duraciones: 20–60 s para alcance, 2:30–4 min como base, 6–12 min solo de tema ya probado. **Nunca 60–90 s** (la peor para alcance y cae en el nivel bajo de pago).
- **El invitado pesa tanto como el tema.** Minutos por episodio en Sinergéticos: #555 Dios 7.0 M, #557 Jacobo Grinberg 2.5 M (un solo clip de 8.6 min hizo 2.4 M), #556 IA contada como miedo 1.1 M, #551 visualización 0.65 M. Liderazgo, negocio y emprendimiento: 2–15 mil por día. YouTube no predice Facebook (`informes/INFORME-8`).
- Temas: pareja/infidelidad es el más constante; salud y adicciones/cárcel subieron en 2026; dinero bajó; «sin tema claro» es la mitad de lo publicado y lo peor.
- La IA como tema rinde un tercio; solo entra contada como dinero, advertencia o fe, nunca como herramienta.
- Lo que separa a los ganadores de una tanda no es la retención (casi todos pasan 50 % al segundo 10) sino **la discusión en comentarios**. Los de pleito doctrinal se comentan; los de consejo («Si eres padre…») se comparten; los introspectivos y los de título técnico se quedan abajo.

## 3. Quién ve las páginas

60 % mujeres; 35–64 años = 67 %; el grupo más grande son mujeres de 45–54. México 56 % de los minutos, Estados Unidos 13 %, Colombia 7 %. Dinero lo ven hombres de 25–44; hijos, historia de vida, fe y salud las ven mujeres y mayores. Escribir títulos para una mujer de 35–64 en México. (`meta/publico.py`.)

## 4. El arranque y el título

- Meta de retención: **50 % o más de la gente sigue en el segundo 10** (25 de 27 reels de más de 100 mil lo cumplen). (`informes/INFORME-5`.)
- El arranque es el título dicho en voz alta. Nada de contexto ni saludo. Dinero concreto, número o historia retienen; lo abstracto y las preguntas a media frase espantan.
- **Arranque fuerte (idea de Saúl, a prueba):** buscar en todo el tramo la frase o dos frases más polémicas y ponerlas en los primeros 10–20 s, antes del cuerpo. La pregunta de Jorge va solo si sin ella no se entiende. `clipper/gancho.py` y los `tramos` de los cortes ya permiten pegar el gancho antes.
- Fórmula de titular: [gatillo] + [lo tuyo] + [algo concreto], 7–10 palabras. Edad, enfermedad y número suben; pregunta, pobre/rico y primera persona bajan. (`informes/INFORME-3`, paquete completo en `contenido/Datos de titulares…`.)
- Correcciones de Saúl a los títulos: rechazó los técnicos («La evidencia más contundente…») y pidió más misterio. Aprobó la afirmación directa («La ciencia ya demostró que Dios existe») y no regalar la respuesta («Lo que a los curas no les gusta decirte»).
- No prometer en el título algo que no se oye (ejemplo: la voz de alguien fuera de micrófono se pierde al cortar silencios).

## 5. Los tres formatos (todos 1080x1350)

- **CLIP** («video en cuadrado»): franja blanca fija arriba con el título en Impact negro y la parte fuerte en rojo, todo el video; abajo el video centrado en quien habla. Sin subtítulos, sin logo. Es el largo y el que monetiza. `render.hacer(..., formato="clip")`.
- **REEL** («vertical»): cuadro completo, título blanco con contorno los primeros 5 s (palabra sensible camuflada), subtítulos de 1–3 palabras, logo abajo. `render.hacer(..., formato="reel")`. Versión de un solo archivo que también corre en Windows: `estilo-reel/reel.py`.
- **LARGO ligero** (10 dic 2026, a petición de Saúl: «otro tipo de edición que no se vea tan pesado, solo efectos de sonido, sin música»): cuadro completo sin franja; título 5 s en Montserrat blanco con la parte fuerte en amarillo; subtítulos en minúsculas de 2–4 palabras; frases clave en amarillo con acercamiento y «pop»; acercamiento leve alterno para tapar los cortes de silencio; «whoosh» al abrir, entre tramos y antes del cierre; sin música. `ligero.hacer(...)`. **Saúl todavía no confirma que este estilo sea el que quería ni el volumen de los efectos.**
- Los tres cierran con la tarjeta «Escucha el episodio completo» (`clipper/activos/salida.mp4`). Audio final a −14 LUFS (`nivelar.py`).

## 6. Flujo de una tanda

1. Bajar el episodio en 1080p con yt-dlp (video y audio aparte, unir con ffmpeg). Títulos en español: `--extractor-args youtube:lang=es`.
2. `transcribir.py <video> <carpeta>`: Whisper local, tiempo por palabra, pedazos de 10 min, se puede reanudar.
3. **Antes de escoger nada, medir qué ya publicó el equipo de ese episodio** con `cubierto.py` o `usados.py`. El equipo sube su tanda el día del estreno. Del #562 ya habían publicado 70 de 94 min y solo quedaron 7 cortes libres. No recomendar un episodio sin medir esto.
4. Escribir los cortes en `<episodio>/cortes.json` (tramos por frase inicial y final con el segundo aproximado; `arreglos` corrige palabras del subtítulo: `_` une, `∅` oculta).
5. Revisar los subtítulos sin renderizar con `seco=True`.
6. Renderizar uno a la vez y con prioridad baja (`nice -n 15`).
7. `revisar.py` (tamaño, duración, volumen, silencio al arranque, hoja de fotogramas) y `nivelar.py`.
8. Volver a transcribir el video terminado y comparar con los subtítulos.
9. Mirar la franja inferior de cada tramo en busca de letreros quemados (punto 7).
10. Entregar con un archivo de títulos. Se publica a mano o, si Saúl lo pide, por Zernio con `publicar_zernio.py` (primero uno solo para comprobar que corre, luego el resto programado).

## 7. Errores que ya se cometieron

- **Subir por la API.** Los 12 videos de la primera tanda subidos por la API quedaron «publicados» con 0 reproducciones a las 24 h; Facebook no los distribuyó. Luego se subieron a mano y sí corrieron. Por eso `subir.py` no viene en este repositorio.
- **Publicar por Zernio sí distribuye (probado el 17 dic 2026).** Zernio usa su propia app de Meta, ya aprobada. El primer video subido así (`clipper/publicar_zernio.py`) quedó público y juntó 31 vistas en 6 minutos; por la API directa eran 0 en 24 horas. Falta ver en el panel, a las 48 h, en qué nivel de pago cae.
- Whisper adelanta hasta medio segundo la primera palabra después de una pausa. Al quitar silencios se perdía esa palabra del subtítulo. `render.repartir` reparte las palabras por dónde suenan de verdad.
- El video de YouTube trae letreros quemados abajo («Suscrito» y el rojo «Únete al canal»). `letreros.py` solo detecta el primero. Los rangos se anotan en `<episodio>/ajustes.json` (`letreros`: inicio, fin, fracción de arriba que se conserva) o se termina el corte antes.
- El ajuste de volumen de una sola pasada dejaba −15 / −16.5 LUFS con invitados de muchas pausas; por eso existe `nivelar.py`.
- Proyectar dinero con la tarifa de la página salió alto. La ganancia de una tanda se lee del panel, video por video.
- Leer una tanda a las 21 h castiga a los videos que salieron al final.
- Los capítulos de YouTube no siempre coinciden con los tiempos del archivo bajado.
- Nombres propios en los subtítulos: van en la lista `propios` de `ajustes.json`.
- Palabras sensibles dichas en voz alta: Saúl pidió silenciar el audio y pixelar la boca (`censurar.py`) y ver el resultado antes de publicar.

## 8. Cuándo medir

A menos de un día un video lleva un tercio de sus vistas; a 2 días ~70 %; a 3–5 días ~93 %; después de 7 días casi no se mueve (los virales siguen semanas). **Primera lectura a las 48 h, veredicto a los 7 días**, y a los 14 solo los que pasaron 100 mil. A las 48 h también se lee en el panel en qué nivel de pago cayó cada uno. (`meta/maduracion.py`.)

## 9. Resultados de las tandas propias

- **#555 «¿Dios es real?»** (6 clips y 6 reels, publicados a mano el 2 dic 2026): a 7 días, 1,098,537 vistas, 806,903 minutos, 9,183 compartidos y 2,315 seguidores. Los 6 clips dieron el 83 % de los minutos. Mejor: «La prueba más grande de que Jesús es Dios» 358 mil. Los otros 35 videos de la página en esos días: mediana 3,695 vistas. Dejó 59.37 dólares (nivel bajo de pago; al normal habrían sido ~150). Datos en `clipper/555/metricas/`.
- **#562 Yokoi Kenji** (10 dic 2026): 2 clips, 5 reels y 8 largos ligeros (1:57–3:53). Publicados los 15 por Zernio el 17 dic 2026, de 15:25 a 16:45, uno cada 5 minutos (decisión de Saúl; orden y ligas en `clipper/562/publicar.json` y `zernio.json`). Tres largos (2, 4 y 6) traen completo un reel de la misma tanda: sirve para ver si Facebook castiga esa repetición. Falta la lectura de 48 h y de 7 días.

## 10. Historia de las páginas (para leer bien los datos)

- Monetizan desde 2023. Sinergéticos es la más antigua; después abrieron Jorge Serratos, que paga más. Juntas daban 12–15 mil dólares al mes (nov 2023–abr 2024).
- 18 abr 2024: Facebook restringió Sinergéticos y todo se pasó a JS. Sinergéticos se apaga en un día (214 → 25 dólares diarios) y no volvió a pasar de 60 al día hasta oct–nov 2026.
- Oct 2025–jul 2026: Sinergéticos publicó frases motivacionales, 20–52 M de vistas al mes y solo 50–85 dólares al mes.
- Agosto 2026: hackeo de las cuentas; se cayó la monetización. Las páginas se recuperaron.
- Desde entonces **publican poco a propósito** para no arriesgar otra restricción por contenido repetido: JS 136 videos al mes contra 1,180 de antes. El hueco es volumen, y hay que subirlo poco a poco y solo con material nuevo.
- Nov 2026: Sinergéticos volvió a pagar con clips de 6–9 min (2,051 dólares en el mes).
- Antes «clip» era un video normal de 2–3 min y «reel» el corto. Hoy Facebook los lista todos como reel: se distinguen por duración.

## 11. Lo que sigue abierto

- Por qué 11 de los 12 videos de la tanda #555 pagan en el nivel bajo.
- Si el arranque fuerte gana contra la versión normal (prueba hecha con el clip 6 del #555, sin medir).
- Si a Saúl le gusta el formato LARGO ligero.
- Si lo publicado por Zernio paga en el nivel normal o en el bajo (leer el panel a las 48 h de la tanda #562).
- Si los momentos donde la gente regresa en YouTube (los picos de la curva, en `../contenido-largo-youtube/`) sirven para escoger clips: es la mejor pista que hay de qué quiere ver la gente de un podcast ya publicado, pero no se ha medido contra la paga en Facebook.
