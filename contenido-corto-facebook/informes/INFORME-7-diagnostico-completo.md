# Informe 7 — Diagnóstico completo: por qué pagó 2024 y qué se puede repetir hoy

Hecho el 24 de noviembre de 2026. Fuente: Meta Graph API, **todos** los videos de las dos páginas de junio de 2023 a hoy
(33,524 de Jorge Serratos y 11,472 de Sinergéticos), con vistas, minutos vistos y curva de retención de cada uno,
más la ganancia diaria de cada página desde noviembre de 2023.

> **Corrección a los informes 4 y 6.** Las descargas anteriores usaban la lista de "reels" de Facebook, que deja fuera
> los videos normales. Faltaba más de la mitad de lo publicado: todos los clips de 2 a 12 minutos. El Informe 6 dice
> que Jorge Serratos no tenía videos de enero a marzo de 2024 y que el dinero venía de reels de 38 segundos; las dos
> cosas están mal. Este informe las reemplaza.

Datos: `meta/*_videos.json` (crudos), `meta/js_todo_norm.json` y `meta/todo_norm.json` (limpios), `meta/linea_tiempo.json`.
Scripts: `meta/descargar_videos.py`, `meta/linea_tiempo.py`, `meta/etapas.py`, `meta/largos_probados.py`, `meta/analisis_2024.py`.

"Vista" = reproducción de 3 segundos o más. "Minutos" = minutos vistos en total. "r10" = parte del público que sigue en el segundo 10.

## 1. La regla que explica casi todo: Facebook paga por minutos vistos

| Etapa (Jorge Serratos) | Videos al mes | Vistas al mes | Minutos al mes | Min por vista | $ al mes | $ por cada 1,000 min |
|---|---|---|---|---|---|---|
| 2024 ene–abr | 606 | 33 M | 27 M | 0.82 | $4,640 | 0.17 |
| **2024 may–ago (pico)** | 924 | 70 M | **59 M** | 0.84 | **$21,481** | **0.36** |
| 2024 sep–dic | 1,178 | 46 M | 27 M | 0.59 | $5,644 | 0.21 |
| 2025 ene–jun | 922 | 82 M | 55 M | 0.66 | $10,008 | 0.18 |
| 2025 jul–dic | 1,161 | **133 M** | 68 M | 0.51 | $15,365 | 0.23 |
| 2026 ene–jul | 1,183 | 79 M | 53 M | 0.67 | $9,780 | 0.19 |
| 2026 ago–nov (tras el hackeo) | **136** | 12 M | **5 M** | 0.44 | $3,584 | (cobra sobre todo el catálogo viejo) |

- **Fuera del pico, cada 1,000 minutos vistos pagan unos $0.20, y lleva así tres años.** Sinergéticos pagó parecido: $0.33 en noviembre–diciembre de 2023,
  $0.20 a principios de 2024 y $0.20 en noviembre de 2026 (9.5 M de minutos → $1,921).
- **Las vistas solas engañan.** El segundo semestre de 2025 tuvo casi el doble de vistas que el pico de 2024 (133 M contra 70 M al mes)
  y ganó menos, porque eran videos cortos: 0.51 minutos por vista contra 0.84.
- **Cuenta rápida para cualquier meta:** $15,000 al mes ≈ 75 M de minutos; $20,000 ≈ 100 M; $30,000 ≈ 150 M (a $0.20).

## 2. Por qué pagó tanto mayo–agosto de 2024

Fueron dos cosas a la vez:

1. **Más minutos.** 59 M al mes, el doble que a principios de año. Es un nivel que Jorge Serratos volvió a alcanzar en 2025 y 2026 (53–68 M).
2. **Cada minuto pagó casi el doble ($0.36 contra $0.17–0.23).** Eso no se ha repetido en ninguna otra etapa.

Lo que cambió en esos meses fue el formato: **entraron los videos de 8 a 12 minutos.**

| Duración (JS, may–ago 2024) | Videos | Vistas típicas | Pasó 100 mil | Minutos que dejó cada video |
|---|---|---|---|---|
| 2 a 3 min | 1,197 | 5,300 | 12 % | 70 mil |
| 3 a 5 min | 750 | 6,600 | 15 % | 85 mil |
| 5 a 8 min | 47 | 14,400 | 23 % | 154 mil |
| **8 a 12 min** | **42** | **266,500** | **55 %** | **1.2 millones** |
| Más de 12 min | 16 | 125,100 | 56 % | 691 mil |

- **58 videos de 8 minutos o más dieron 62 M de minutos: la cuarta parte de todo el pico**, con menos del 2 % de los videos.
- **Eran temas ya probados.** De esos 58, 51 llevaban el título de un clip corto que ya se había publicado, y en 39 ese corto ya había
  pasado las 100 mil vistas. Ejemplos: "No dejes que tus hijos vayan a pijamadas" (10.9 min, 5.6 M de vistas; el corto había hecho 13.5 M),
  "Tus vacas te mantienen pobre", "Levantarse a las 8:00 am es de pobres", "La mejor respuesta a un te amo".
- **El pago por minuto subió junto con los videos largos.** En marzo, el 28 % de los minutos venía de videos de 3 minutos o más y cada
  1,000 minutos pagaban $0.08; en julio era el 73 % y pagaban $0.54; en septiembre bajó al 39 % y pagó $0.28.
- **Lectura (deducción, no dato de Facebook):** en 2024 Facebook pagaba por anuncios dentro del video, y los videos de 3 minutos o más
  llevaban anuncios a media reproducción. Por eso el mismo minuto valía más. Ese programa cambió: en 2026 el 62 % de los minutos de
  Jorge Serratos vino de videos de 3 minutos o más y el pago siguió en $0.19.
- **No fue el público:** Estados Unidos se mantuvo entre el 11 y el 14 % del tiempo visto todo 2024; mujeres ~60 %, mayores de 45 ~43 %.

**Conclusión:** la mitad del pico (el pago doble por minuto) dependía de reglas de Facebook que ya no están. La otra mitad
(muchos minutos con videos largos de temas probados) sí se puede repetir.

## 3. Lo que pasó después, etapa por etapa

- **Septiembre de 2024:** se dejaron de subir videos largos (de 36 M de minutos en videos de más de 5 min en junio a 1.7 M en septiembre)
  y la ganancia bajó de $15 mil a $4 mil. Falta saber por qué se dejaron de subir.
- **2025:** se compensó con volumen y resubidas. **Más de la mitad de los minutos (55–59 %) vino de resubir videos.** Funcionó:
  $10–18 mil al mes.
- **2026 enero–julio:** las resubidas empezaron a rendir menos (ver sección 4). Volvieron los videos largos, y los de **temas nuevos**
  rindieron 4 veces más que los repetidos.
- **Agosto de 2026 (hackeo):** Jorge Serratos pasó de 1,180 videos al mes a 136. Los minutos nuevos cayeron de 53 M a 5 M al mes.
  Lo que gana hoy ($3.6–4.8 mil al mes) viene sobre todo de videos viejos que se siguen viendo.
- **Sinergéticos:** su mejor época fue 2023 (53 M de minutos al mes de junio a diciembre; $10.6 mil en noviembre y $17.7 mil en
  diciembre, que es desde donde hay ganancias). Se cortó el 18 de abril de 2024 por el baneo
  (de $214 a $25 de un día para otro) y estuvo dos años y medio sin pasar de $60 al día. **En noviembre de 2026 volvió a pagar** a la tarifa
  normal: 7 clips de 6 a 9 minutos de un mismo podcast ("Así se llega al infierno", 2.3 M de vistas; "La técnica para ver sin usar tus ojos",
  1.6 M) dieron 8 M de minutos y $1,921 en el mes.

**El hueco de hoy no es el alcance ni la tarifa: es que se publica la décima parte de lo que se publicaba.**

## 4. Resubir: cuánto dependían de eso y qué tan gastado está

| Etapa (JS) | % de videos que eran resubida | % de los minutos que vino de resubidas | Resubida de un viral que volvió a pasar 100 mil | Video nuevo que pasó 100 mil |
|---|---|---|---|---|
| 2024 may–ago | 21 % | 33 % | 30 % | 11 % |
| 2025 ene–jun | 42 % | **55 %** | **44 %** | 9 % |
| 2025 jul–dic | 38 % | **59 %** | 28 % | 11 % |
| 2026 ene–jul | 39 % | 38 % | **18 %** | 6 % |

- **Resubir un viral sí funcionaba**: en su mejor momento, casi la mitad volvía a pasar las 100 mil vistas.
- **Se ha ido gastando**: del 44 % al 18 % en un año, aun antes de contar las reglas nuevas de Facebook.
- **En videos largos ya se invirtió.** En 2026, un video de más de 5 minutos de un tema **nuevo** dejó 287 mil minutos; uno de un tema
  ya repetido, 73 mil.
- **Entre páginas el tema se traslada.** En 2024, de 95 clips virales en Sinergéticos, 54 también pasaron las 100 mil en Jorge Serratos
  (57 %, contra 12 % de un clip cualquiera). Lo que se repite es el tema, no el archivo.

## 5. Nichos: qué temas han funcionado en las dos páginas

Porcentaje de videos que pasó las 100 mil vistas en Jorge Serratos:

| Tema | 2024 pico | 2025 jul–dic | 2026 ene–jul | Lectura |
|---|---|---|---|---|
| **Pareja e infidelidad** | 18 % | 31 % | 17 % | el más constante en todas las etapas y en las dos páginas |
| **Hijos y crianza** | 22 % | 19 % | 9 % | fuerte en 2023–2025, bajó en 2026 |
| **Dinero y pobreza** | 19 % | 17 % | 7 % | fue el motor de 2024 (30 % de los minutos); en 2026 bajó mucho |
| **Salud y cuerpo** | 9 % | 21 % | 17 % | subió en 2025–2026 |
| **Adicciones y cárcel** | 6 % | 31 % | 45 % | 56 videos en 2026, 25 pasaron 100 mil ("Una cajetilla de cigarros cambió mi vida", 6 M) |
| Espiritual | 14 % | 22 % | 11 % | irregular; en noviembre de 2026 fue lo que revivió Sinergéticos |
| Sin tema claro | 9 % | 9 % | 5 % | **la mitad de lo que se publica y lo que menos pega** |

- **Títulos:** en los clips de 2024, los de "pobre contra rico" fueron los mejores (31 % pasó 100 mil), luego los que revelan algo
  (18 %), las preguntas (17 %) y los que llevan número (16 %). La afirmación genérica, que es el 63 % de los títulos, quedó en 10 %.
- **Palabras camufladas** (alcoh0l, c4nc3r, d14b3t3s): no frenan el alcance. En 2026 pasó las 100 mil el 30 % de los que las llevaban,
  contra el 12 % del resto, aunque es sobre todo por el tema. Con números hay más casos probados que con asterisco.

## 6. Retención: el segundo 10 manda igual en clips largos

| r10 del clip (JS 2024) | Clips | Vistas típicas | Pasó 100 mil | Pasó 1 millón |
|---|---|---|---|---|
| Menos de 40 % | 1,494 | 2,100 | 2 % | 0.2 % |
| 40–50 % | 1,577 | 4,300 | 11 % | 1.2 % |
| 50–60 % | 722 | 12,000 | 24 % | 3.7 % |
| **60 % o más** | 233 | **141,000** | **57 %** | **14 %** |

Es el mismo umbral del Informe 5 (≥ 50 % en el segundo 10), ahora confirmado con 4,100 clips largos de 2024.

## 7. El arrastre de un viral

- **Los videos subidos antes del viral no ganan nada** (0.8 a 1 vez lo normal en los 7 días previos, en las dos páginas).
- **Los subidos de 5 a 10 días después sí**: en Sinergéticos, de 1.5 a 2.5 veces las vistas normales, y los seguidores nuevos de 2 a 2.8 veces.
- El público nuevo llega con retraso porque un viral tarda varios días en llegar a su tope.
- Es una tendencia con pocos casos aislados (5 en Sinergéticos, 10 en Jorge Serratos).

## 8. El baneo de Sinergéticos (18 de abril de 2024)

En los cinco días previos se publicó: una palabra disfrazada ("4d1cci10n3s"), títulos de sexo y drogas ("Tengo 104 años y todavía la pongo",
"Escondía sustancias en los pañales de mi hija"), promesas de salud ("Sí se puede revertir el envejecimiento", "La cura para la diabetes",
826 mil vistas), "Comenta la palabra…" en 9 de cada 10 reels y el mismo clip dos veces el mismo día. No se puede saber cuál fue la causa
sin el aviso de Facebook. **Las promesas de curar enfermedades y pedir comentarios son el riesgo que conviene evitar** ahora que la página revive.

## 9. Qué se puede repetir hoy: reglas del clipeador (versión 3)

1. **La unidad que se mide son minutos vistos, no vistas.** Meta por página y por semana en minutos.
2. **Tres cortes por cada momento bueno del podcast:**
   - **Corto de 20 a 60 s**: prueba el tema y trae alcance. Es barato y dice en 48 horas si el tema pega.
   - **Clip de 2:30 a 4 min**: el formato base.
   - **Largo de 6 a 12 min**: el que deja el dinero (5 a 15 veces más minutos por video). **Solo de temas cuyo corto ya pegó**
     (r10 ≥ 50 % o más de 100 mil vistas), o de los temas más fuertes del podcast.
3. **Tema antes que frase.** Prioridad: pareja e infidelidad, adicciones y cárcel, salud, hijos, dinero concreto. Si un momento no cae en
   ningún dolor claro, se descarta: es la mitad de lo publicado y lo que menos rinde.
4. **Reutilizar el ángulo, no el archivo.** Un tema que pegó se vuelve a atacar con otro invitado, otro podcast u otro tramo.
   El catálogo de virales desde 2023 sirve como lista de temas y títulos probados.
5. **Título:** pobre contra rico, revelación, pregunta o número; nunca afirmación genérica. Palabra sensible camuflada con números y que se siga leyendo.
6. **Arranque:** el título se dice en los primeros 4 segundos y del segundo 3 al 10 viene algo concreto (Informe 5). Meta: r10 ≥ 50 %.
7. **Cuando un clip despega, la semana siguiente se sube lo mejor guardado**, no relleno.
8. **Filtro de riesgo antes de publicar:** promesas de cura, sexo explícito, pedir comentarios, el mismo clip dos veces el mismo día.

## 10. Validación semana a semana

Cada lunes, por página: videos publicados (y cuántos de 5 minutos o más), minutos vistos, % de videos con r10 ≥ 50 %, ganancia de la semana
y $ por cada 1,000 minutos. Punto de partida (semana del 9 de noviembre de 2026):

| Página | Videos | De 5 min o más | Minutos | Videos con r10 ≥ 50 % | $ de la semana |
|---|---|---|---|---|---|
| Jorge Serratos | 52 | 0 | 1.6 M | 40 % | $1,717 |
| Sinergéticos | 39 | 6 | 6.1 M | 54 % | $720 |

Hipótesis a probar, una por una: (a) los largos de 6–12 min de tema probado dejan más de 200 mil minutos cada uno;
(b) la tarifa se mantiene en ~$0.20 por 1,000 minutos; (c) los temas de la lista de prioridad pasan 100 mil el doble de veces que el resto.

## 11. Lo que no sé

- **Si el pago doble de 2024 fue por los anuncios a media reproducción.** Lo confirma el desglose de ganancias por tipo en Meta Business Suite.
- **Por qué Jorge Serratos publica hoy la décima parte**: decisión propia o alguna restricción después del hackeo.
- **Cómo se armaban los videos de 10–12 minutos de 2024**: un tramo largo del podcast o varios clips pegados.
- **Qué prohíben exactamente las reglas nuevas** sobre contenido repetido (versión larga de un tema ya publicado, mismo tramo con otro título).
- **La ganancia por video.** Facebook solo da la de la página por día; lo de "minutos por video" es la mejor aproximación.
- Antes de noviembre de 2023 no hay ganancias en la API; de 2023 solo hay vistas y minutos.
