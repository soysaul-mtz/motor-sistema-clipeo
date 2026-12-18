# Informe 8 — Los últimos 20 podcasts, ordenados por potencial en Facebook

Hecho el 24 de noviembre de 2026. Canal: youtube.com/@jorgeserratos, episodios #540 a #558 más el podcast en vivo con
Miguel Quintana Pali. No se descargó ningún video: solo la ficha (título, descripción, capítulos, vistas) y los subtítulos
automáticos de cada uno (245 mil palabras).

## Cómo se ordenó

Tres pruebas, de la más fuerte a la más débil:

1. **Cómo les fue de verdad a sus clips en Sinergéticos.** De 19 de los 20 ya se subieron clips (de 7 a 20 por episodio).
   Se identificó de qué podcast salió cada clip comparando lo que se dice en el clip con los subtítulos del podcast.
   Se mide la retención en el segundo 10 (r10), cuántos clips llegaron a 50 % o más, cuántos pasaron 100 mil vistas,
   los minutos vistos, y las vistas contra lo que hacía la página esos mismos días ("veces lo normal").
2. **Cómo le ha ido a ese tema en todo el catálogo** (37,700 videos de las dos páginas desde 2023).
3. **De qué trata el episodio**: capítulos y subtítulos contra los temas que pagan (Informe 7).

Datos: `youtube/ranking.json`, `youtube/clips_fb.json`. Scripts: `youtube/subs.py`, `youtube/cruzar_fb.py`, `youtube/ranking.py`.

**Límites.** La prueba 1 sale solo de Sinergéticos; en Jorge Serratos casi todo lo publicado es de catálogo y no se pudo
ligar a estos episodios. En septiembre y principios de octubre la página estaba casi apagada, así que los episodios #540 a
#545 se midieron en peores condiciones (por eso pesa más la retención que las vistas). El #557 y el #558 tienen menos de
una semana. Del podcast en vivo no hay clips ni capítulos.

## El orden

### Potencial alto

| # | Episodio | Clips | r10 típico | Clips con r10 ≥ 50 % | Pasaron 100 mil | Minutos vistos | Veces lo normal |
|---|---|---|---|---|---|---|---|
| 1 | **#555 ¿Dios es real?** · José Carlos González-Hurtado (127 min) | 15 | 0.58 | 100 % | 7 | 6.1 M | 9.3 |
| 2 | **#551 La forma correcta de visualizar** · Alejandro Cardona | 13 | 0.59 | 92 % | 5 | 566 mil | 10.2 |
| 3 | **#556 ¿La IA ya se salió de control?** · Manuel de León | 15 | 0.62 | 87 % | 2 | 1.0 M | 2.9 |
| 4 | **#557 El método Jacobo Grinberg** · Karla Valdivia | 12 | 0.51 | 58 % | 1 | 2.1 M | 1.1 |

1. **#555 Dios.** Es el mejor por mucho: los 15 clips retuvieron bien, 7 pasaron las 100 mil vistas y los 6 largos de 6 a 9 minutos
   dieron la mayor parte de los minutos de noviembre en Sinergéticos ("Así se llega al infierno", 2.3 M de vistas). Dura más de dos horas y solo se ha usado
   una parte. **Sin usar:** señales del fin de los tiempos (min 83), los 500 que vieron a Jesús resucitado (min 60), la universidad
   como fábrica de ateos (min 23), cómo enseñarle a un hijo a creer en Dios (min 19), milagros eucarísticos (min 61), Galileo era católico (min 43).
2. **#551 Visualizar.** El más parejo: 5 de 13 clips pasaron las 100 mil y casi todos retuvieron. **Todos son cortos de 1 a 4 minutos;
   no se ha hecho ningún largo.** Es la oportunidad más clara: versión extendida de "Nunca mires algo que no quieres que te pase"
   (378 mil), "La IA no tiene a Dios en la ecuación" (292 mil), "Cómo visualizar de forma correcta" (198 mil) y "Así programo mi mente para ganar" (102 mil).
3. **#556 IA.** La retención más alta de los 20. "Quieren apagar la luz del planeta" (3.7 min) llegó a 1.3 M y "Los celulares van a
   desaparecer" a 222 mil. Tampoco tiene largos. El tema de IA casi nunca pegó en el catálogo (8 %); aquí funciona el ángulo de miedo:
   qué va a desaparecer y qué hacer. **Sin usar:** recomendaciones para mayores de 45 (min 53), que es casi la mitad de su público.
4. **#557 Jacobo Grinberg.** Un solo clip lo hizo todo: "La técnica para ver sin usar tus ojos" (8.6 min, 1.6 M de vistas, 2 M de minutos).
   Los otros largos se quedaron en 6 a 24 mil. El potencial está concentrado en ese ángulo. **Sin usar:** cómo sacar el mayor
   potencial de tu hijo (min 30) y la demostración en vivo (min 61).

### Potencial medio

| # | Episodio | Clips | r10 típico | Clips con r10 ≥ 50 % | Pasaron 100 mil | Minutos vistos | Veces lo normal |
|---|---|---|---|---|---|---|---|
| 5 | **#546 Tu relación con Dios define tu libertad financiera** · María Prieto | 17 | 0.45 | 18 % | 0 | 75 mil | 3.1 |
| 6 | **#552 Lo perdí todo y construí un imperio** · Estiben Handal (105 min) | 18 | 0.50 | 50 % | 1 | 239 mil | 1.4 |
| 7 | **#548 Cómo salir de la Matrix** · Pablo Merino | 13 | 0.45 | 23 % | 2 | 212 mil | 3.4 |
| 8 | **#547 Cómo hacer dinero con tu canal de YouTube** · Eloísa Wolf (105 min) | 18 | 0.50 | 56 % | 1 | 136 mil | 1.1 |
| 9 | **#549 5 enfermedades por dormir mal** · Dra. Elisa Sacal | 18 | 0.36 | 11 % | 0 | 30 mil | 0.6 |
| 10 | **#540 La bendición de tocar fondo** · Güero Franco | 7 | 0.49 | 29 % | 0 | 10 mil | — |
| 11 | **#542 Cómo construir riqueza desde cero** · Alejandro Cardona | 16 | 0.45 | 19 % | 0 | 32 mil | 1.9 |

5. **#546 María Prieto.** Es el episodio con más contenido de pareja, el tema más constante de todo el catálogo (19 % pasa 100 mil).
   Sus clips hicieron 3 veces lo normal de esos días, pero con títulos flojos y el nombre de la invitada pegado al título.
   **Sin usar, con títulos ya probados:** "No existe el 50/50" (min 39; ese ángulo ya dio 3.8 M y 1.8 M), "Por eso las parejas se divorcian"
   (min 48), "Por esto estás soltera" (min 27), "Si alguien no me pegaba, significaba que no me amaba" (min 7).
6. **#552 Estiben Handal.** Retiene parejo (la mitad de los clips en 50 % o más). "La mayor mentira de bienes raíces" llegó a 344 mil.
   **La parte de la cárcel ya se probó con 7 clips y ninguno pasó de 8 mil**; en el catálogo los títulos de cárcel casi nunca pegan (1 de 31).
   Lo que sirve de aquí es dinero y bienes raíces: "Nunca compres si te dicen esto" (min 46), "El peor error financiero" (min 30).
7. **#548 La Matrix.** Dos clips pasaron las 100 mil ("No veo tele desde hace 15 años", "Por esto no atraes lo que quieres"), pero el
   episodio es muy abstracto y solo 1 de cada 4 clips retuvo. Quedan pocos ángulos concretos: "Eres pobre por tu decisión" (min 6),
   "Cómo conseguir pareja si eres feo" (min 43).
8. **#547 Eloísa Wolf.** Sorprende: retiene bien y un clip pasó las 100 mil, cuando el tema de redes y YouTube es el peor de todo
   el catálogo (2 % pasa 100 mil). Sirve para un público chico; no va a jalar la página.
9. **#549 Dormir mal.** El tema es de los más probados (19 % en 2026; "No despiertes entre las 12 y las 3 am" hizo 8 M), pero los
   18 clips de este episodio retuvieron mal: la explicación médica larga no aguanta el arranque. **Queda un tiro casi seguro:**
   "Las mujeres necesitan 20 minutos más que los hombres" (min 62), título que ya dio 8.6 M, 6.3 M y 3.0 M.
10. **#540 Güero Franco.** Adicciones, Dios y divorcio, tres temas fuertes. Solo se subieron 7 clips cuando la página estaba apagada,
    así que casi no hay prueba. Vale la pena volver a clipearlo con arranque fuerte: "A los 18 años ganaba más de $100,000" (min 7),
    "Mi vecino perdió a su hijo en un segundo de distracción" (min 52).
11. **#542 Riqueza desde cero.** Cardona retiene (ver #551), pero invertir y riqueza es de lo que menos pega (3 % en 2026).
    Rescatable: "Mitos sobre la deuda" (min 6) y "La trampa del estilo de vida" (min 43).

### Potencial bajo

| # | Episodio | Clips | r10 típico | Clips con r10 ≥ 50 % | Pasaron 100 mil | Veces lo normal |
|---|---|---|---|---|---|---|
| 12 | **#545 La entrevista que todo padre debe ver** · Diego Argaiz | 12 | 0.36 | 8 % | 0 | 0.8 |
| 13 | **#558 Secretos financieros para evitar la quiebra** · Mara Pérez | 11 | 0.44 | 27 % | 1 | 0.2 |
| 14 | **#541 Tengo una enfermedad incurable** · Juan Carlos Mouret | 8 | 0.36 | 0 % | 0 | 2.0 |
| 15 | **#550 La generación más infeliz de la historia** · Salvador Alva | 18 | 0.44 | 11 % | 0 | 0.5 |
| 16 | **#554 Dirigí una empresa millonaria a los 28** · Alejandro Litchi | 8 | 0.42 | 12 % | 0 | 0.7 |
| 17 | **#544 Las personas que amas te están apagando** · Nery D | 19 | 0.37 | 11 % | 0 | 0.5 |
| 18 | **#553 Ex ejecutiva de Google y Meta** · María Fernández Guajardo | 18 | 0.40 | 11 % | 0 | 0.3 |
| 19 | **#543 Cómo comprar casas en inversión** · Antonio Hernández | 19 | 0.28 | 0 % | 0 | 0.4 |
| 20 | **Podcast en vivo** · Miguel Quintana Pali (44 min) | 0 | — | — | — | — |

12. **#545 Diego Argaiz.** Es el más visto en YouTube de los 20 (270 mil) y el tema de hijos es bueno, pero en Facebook solo retuvo un
    clip ("No quiero que mis hijas vayan a la universidad", 39 mil). Lo que funciona en YouTube no se trasladó.
13. **#558 Mara Pérez.** Lleva dos días. Liderazgo y jefes es tema flojo (6 % en 2026), pero "Fracasé a los 50 y empecé de cero en redes"
    hizo 100 mil en un día. Tiene dos ángulos personales sin usar: "A los 46 años me dio cáncer" (min 5) y "Me dio cáncer por mis pensamientos" (min 38).
14. **#541 Juan Carlos Mouret.** La historia es fuerte (tres meses de vida), pero le cuesta trabajo hablar y la gente se va: ninguno de sus
    8 clips retuvo. Si se usa, que sea con subtítulos grandes y en clip corto.
15. **#550 Salvador Alva.** Propósito y liderazgo; la mitad de lo normal. Un solo ángulo concreto: "En 10 años ya nadie va a poder comprar un carro" (min 33).
16. **#554 Alejandro Litchi.** Historia de empresa, el tema con peor resultado en 2026 (2 %). Su mejor ángulo, "Una mala pareja te lleva a la pobreza", ya se usó y dio 11 mil.
17. **#544 Nery D.** No retuvo, y su tema principal no tiene ningún antecedente que haya funcionado en el catálogo.
18. **#553 María Fernández Guajardo.** Carrera corporativa; la tercera parte de lo normal. Un clip salvable ("La técnica india para tener una mejor vida", 53 mil).
19. **#543 Antonio Hernández.** La peor retención de los 20: ninguno de sus 19 clips llegó a 50 %.
20. **Quintana Pali en vivo.** Sin clips, sin capítulos y 8 mil vistas en YouTube. Es la historia de Xcaret, tema de empresa. Va al final por falta de datos y por tema, no porque esté probado que no funciona.

## Lo que esto enseña para el clipeador

- **El invitado importa tanto como el tema.** El mismo tema probado (dormir) no funcionó con una explicación médica larga, y un tema
  flojo (IA, YouTube) funcionó con alguien que habla concreto y de corrido. Antes de clipear un episodio completo conviene probar 3 o 4 cortos.
- **YouTube no predice Facebook.** El más visto en YouTube (#545, 270 mil) quedó abajo en Facebook, y el #555 con menos vistas en YouTube fue el mejor.
- **Los cuatro de arriba tienen 15 clips que ya pasaron las 100 mil vistas, y solo el #555 y el #557 tienen versiones largas.**
  Hacer los largos del #551 y del #556 es lo primero que yo sacaría.
- **Temas de estos 20 según el catálogo:** pareja 19 %, dormir 19 %, visualizar y mente 17 %, Dios 15 %, casas 15 %; riqueza e invertir 3 %,
  empresa y emprender 2 %, redes y YouTube 2 %.
