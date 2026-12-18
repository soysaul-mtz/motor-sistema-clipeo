# Lo aprendido del contenido largo (YouTube)

Primera versión: 17 de diciembre de 2026. Sale de los datos del canal Jorge Serratos bajados ese día.
Los números se rehacen con `python3 intros.py && python3 informe_intros.py`.

**Para qué sirve este archivo:** decidir qué va en la intro de un podcast y cuáles son sus mejores momentos, con datos y no con gusto.

**Qué tan firme es cada cosa.** Todo lo de aquí son comparaciones entre podcasts ya publicados, no experimentos. Donde dice «firme» es porque el patrón se repite al partir los datos de varias formas; donde dice «indicio», puede ser casualidad o venir del tema del episodio y no de la intro. Nada de esto se ha probado todavía armando una intro con estas reglas y midiéndola.

---

## 1. Qué se midió

- **310 podcasts** grabados (no en vivo), de 40 a 120 minutos, con 20 mil vistas o más, de enero de 2024 a diciembre de 2026. Para ver la evolución se usan también los de 2022 y 2023 (430 en total).
- De cada uno: la curva de retención, su transcripción completa y sus métricas.
- **Todo se mide con el público orgánico.** A muchos podcasts de 2025 y 2026 les llegó público por anuncios, y ese público se va en segundos: con él adentro, un podcast bueno parece malo. La curva orgánica (`retencion_org.json`) lo deja fuera.
- La curva da 100 puntos por video. En un podcast de 70 minutos cada punto son 42 segundos. Por eso aquí se habla de «minuto 1» o «minuto 2», nunca de un segundo exacto.

Cómo leer los números: «minuto 2 = 0.52» quiere decir que al minuto 2 sigue viendo el 52 % del público orgánico que le dio clic.

## 2. Dónde se va la gente

| Momento | Podcasts peores | Lo normal | Podcasts mejores |
|---|---|---|---|
| Primeros segundos | 0.81 | 0.85 | 0.90 |
| Minuto 1 | 0.58 | 0.64 | 0.70 |
| Minuto 2 | 0.46 | 0.52 | 0.57 |
| Minuto 3 | 0.42 | 0.49 | 0.54 |
| Minuto 5 | 0.40 | 0.46 | 0.52 |
| Minuto 10 | 0.35 | 0.42 | 0.47 |
| Minuto 30 | 0.26 | 0.31 | 0.36 |

(«Peores» y «mejores» son el 10 % de cada extremo.)

- **Al minuto 2 ya se fue casi la mitad de la gente. Después del minuto 3 la curva casi no baja:** del minuto 3 al 30 se pierden 18 puntos, menos que en el puro primer minuto (21). Firme.
- **El primer minuto casi no dice cómo le va al resto del video; el minuto 2 y el 3 sí.** Quien sigue al minuto 3 suele quedarse: la relación del minuto 3 con el minuto 30 es fuerte (0.67); la del minuto 1 es casi nula (0.19). Firme.
- Entre un podcast del grupo bueno y uno del malo hay **11 puntos al minuto 2 y 12 al minuto 10**. Ese es el tamaño de lo que se puede ganar o perder.
- El 96 % de los minutos vistos del canal viene de los podcasts de 40 minutos o más. Los shorts casi no suman minutos.

## 3. Cómo abre hoy un podcast

Casi todos abren igual desde 2023 (296 de los 310):

1. **El avance**: un montaje de frases sacadas del episodio. Dura 69 segundos en lo normal (de 33 a 151), trae unas 226 palabras y junta 7 momentos distintos del episodio.
2. **La cortinilla**: unos 8 segundos de música.
3. **La plática**: en 2025 y 2026 arranca casi siempre con saludo («Hola, ¿cómo están? Bienvenidos a un episodio más…») y un rato de plática suelta antes de entrar al tema.

De dónde salen las frases del avance: el 61 % sale del primer 40 % del episodio y solo el 6 % de la última quinta parte.

**Cuánta gente cuesta cada parte** (lo normal): durante el avance se van 27 de cada 100; en el primer minuto de la plática se van 7 más; en el segundo, 2 más.

Evolución: sin avance (2022), el minuto 1 era 0.61 y el minuto 10 era 0.40. Con avance, en 2024, 0.67 y 0.42. En 2026, 0.61 y 0.41. **El avance como formato mueve poco el minuto 10 (unos 2 puntos). Lo que cambia el resultado es qué se pone adentro.**

## 4. Qué distingue a los avances que retienen

### Lo que sí pesa

- **Las cifras tumban la retención.** Avances con dos o más cifras (montos, porcentajes, años, «30 millones de dólares») contra avances sin cifras: minuto 2 de 0.50 contra 0.53; minuto 10 de 0.40 contra 0.43. Dentro de los podcasts de dinero y negocios, que es donde más se usan, la diferencia crece: minuto 1 de 0.59 contra 0.64, minuto 10 de 0.39 contra 0.43, y porcentaje visto del video de 22.8 contra 27.4. Firme.
- **Hablar de negocio en el avance baja; hablarle a la persona de su mente y de su vida sube.** Palabras de negocio (empresa, vender, clientes, marca, inversión, facturar) van con menos retención al minuto 2. Palabras de mente (mente, creencias, emociones, hábitos, disciplina) van con más, y es la relación más fuerte que se encontró con el minuto 10. Hablarle de «tú» (tú, tu, te, tienes, puedes) también sube. Firme.
- **Esto se cumple aun dentro de los podcasts de negocios.** En episodios con título de dinero o negocios, los avances que le hablan a la persona y a su mente dan minuto 2 de 0.53 contra 0.49, minuto 10 de 0.43 contra 0.39 y porcentaje visto de 26 contra 24. Es decir: no es solo el tema del episodio, es qué parte de él se escoge para abrir.
- **Un golpe de vida sube el minuto 1, pero no sostiene.** Avances con muerte, cárcel, quiebra, enfermedad o pérdida retienen más en el primer minuto; al minuto 2 y al 10 ya no hay diferencia. Sirve para abrir, no para todo el avance. Indicio.
- **Muchas preguntas del entrevistador en el avance bajan el minuto 1.** Indicio.
- **El ritmo atropellado baja el minuto 1.** Más palabras por segundo, menos retención. Lo normal son 3.3 palabras por segundo. Indicio.

### Lo que no pesa

- **La duración del avance.** Cortos (33–62 s), medios y largos (76–151 s) dan lo mismo al minuto 2 y al 10. No hay que recortarlo ni alargarlo por regla. Firme.
- **Cuántos momentos junta** y **de qué parte del episodio salen.** Sin relación.
- **Que el invitado hable de sí mismo** (yo, mi, me). Sin relación.
- **Abrir con pregunta o con afirmación.** Sin diferencia.

### El tema del episodio

| Tema del título | Minuto 2 | Minuto 30 | % visto |
|---|---|---|---|
| Dinero ligado a mente o hábitos | 0.54 | 0.34 | 28.3 |
| Fe y espiritualidad | 0.54 | 0.33 | 24.7 |
| Mente, emociones y hábitos | 0.53 | 0.32 | 26.1 |
| Familia y pareja | 0.53 | 0.33 | 26.2 |
| Dinero y negocios en plan técnico | 0.51 | 0.29 | 24.4 |
| Historia de vida y otros | 0.51 | 0.30 | 24.5 |

El mismo tema de dinero retiene más cuando se plantea desde la mente y los hábitos («5 hábitos que te mantienen en pobreza») que en plan técnico («cómo ganar dinero con Amazon»). Coincide con lo que se vio en Facebook: el público de estas páginas responde a dinero, fe y miedo dichos de forma personal, no al instructivo.

### Cómo se ve en la práctica (leídos uno por uno, 2026)

**Los que más retienen** (minuto 2 de 0.56 a 0.61):
- Abren con una convicción que cualquiera entiende sin contexto: «La disciplina tarde o temprano vencerá la inteligencia», «No hay un hater rico, todos son pobres», «A los 16 años entré al ejército y le juré a Dios que yo iba a hacer lo que él no era capaz de hacer».
- Traen imágenes concretas en vez de conceptos: los billetes que no se doblan, los niños que limpian los baños de la escuela, el policía que acomodó los billetes de la cartera perdida.
- Dejan oír la pregunta de Jorge que es la promesa del título («¿Cuáles serían 10 hábitos que tendríamos que aprender de los japoneses?») y dan solo el arranque de la respuesta.
- Cierran dejando algo abierto: «tal vez va a ser una de las cosas más fuertes que yo voy a decir y tiene que ver con los hijos».

**Los que menos retienen** (minuto 2 de 0.38 a 0.44):
- Cifras en fila: «el primer año vendimos 80,000 dólares, el segundo 120,000, el tercero 1.2 millones…».
- La ficha de la empresa del invitado: «Nice es una compañía que nos dedicamos a la fabricación y venta de joyería», «Vendemos en 114 países».
- Presumir resultado en vez de dar una idea: la torre en Miami, el primer millón a los 22.
- Frases técnicas que no se entienden sueltas: «el lado comercial», «afiliados», «canal automatizado».
- Y después del avance, plática de relleno antes del tema: de qué equipo de fútbol es el invitado, su cumpleaños, la logística de la grabación.

Fichas para ver ejemplos: `python3 intros.py ver pzDgztHnxbA` (Yokoi Kenji, el mejor de 2026), `6e7grgN58lE`, `SIA4AxBWItQ`; y del otro lado `CO2bPxUUOXo`, `iiejHNBPedg`, `bFflFxqB-SE`.

## 5. El brinco: la gente se salta el saludo

En la curva de muchos podcasts hay un punto, entre el minuto 2.5 y el 12, donde la retención **sube** en vez de bajar. Eso solo pasa cuando la gente brinca hacia adelante y aterriza ahí.

- En 2023 pasaba en el 16 % de los podcasts; en 2024, en el 19 %; **en 2025, en el 66 %, y en 2026, en el 68 %.**
- Aterrizan en el **minuto 6** en lo normal (entre el 5 y el 8).
- En la mitad de los casos aterrizan justo en el inicio de un capítulo de la descripción. Se brincan los capítulos que se llaman «Saludo» o «Presentación» y caen en el primero con título atractivo («Si te va bien en el amor, no tienes suficiente dinero», «Siempre paga las cuentas de tus amigos»).
- Lo que se dice donde aterrizan es casi siempre la primera pregunta de fondo de Jorge: «¿Cuáles serían estos 10 hábitos…?», «Cuando Dios te habla, ¿cómo se escucha?», «¿Cuál es el tiempo de caducidad de la alegría?». Algunas veces aterrizan justo después de un anuncio de patrocinador.
- Cuando la plática arranca con saludo, hay brinco en el 71 % de los podcasts; cuando arranca directo con una pregunta o una historia, en el 43 % (2025–2026).

Lo que esto dice: **una parte del público quiere el tema del título y se salta sola los primeros 5 o 6 minutos.** Lo que no se pudo demostrar: arrancar directo no dio más retención al minuto 10 (0.41 contra 0.42). Baja el brinco, pero en estos datos no sube el resultado. Queda como indicio para probar.

## 6. Los picos: dónde regresa la gente

Además del brinco del arranque, cada podcast tiene unos 8 puntos donde la curva sube: momentos que la gente repite o a los que llega brincando. Están en `intros.json`, campo `picos`, y se leen con `python3 intros.py ver <id>`.

- Son la mejor pista que hay de **qué momento de un podcast ya publicado quiere ver la gente**. Sirven para escoger clips de Facebook de un episodio viejo.
- Las frases que hoy se ponen en el avance **no** son esos momentos: caen en un pico el 22 % de las veces, casi lo mismo que al azar (18 %). Quien arma el avance y el público no están escogiendo lo mismo.
- Un pico tiene medio minuto de margen. Hay que leer la transcripción alrededor para encontrar la frase.

Sin probar todavía: si un clip sacado de un pico paga más en Facebook que uno sacado de otra parte. `../contenido-corto-facebook/youtube/cruzar_fb.py` ya une clips de Facebook con su podcast; falta unirlo con el segundo exacto.

## 7. Cómo armar la intro de un episodio nuevo

Un episodio nuevo no tiene curva, así que se decide con la transcripción y con estas reglas.

1. **Escribe en una línea la promesa del título** (qué se lleva la persona que lo ve).
2. **Saca de la transcripción los candidatos.** Cada uno es una idea completa de 5 a 12 segundos que se entiende sola, sin haber oído lo anterior. Busca de estos cinco tipos:
   - una convicción dicha en una frase corta;
   - una imagen o ejemplo concreto que se pueda ver;
   - la pregunta de Jorge que es la promesa del título, con el arranque de la respuesta y no la respuesta completa;
   - una frase que le habla a quien ve («si a ti te está pasando…»);
   - un golpe de vida del invitado, si lo hay.
3. **Quita**: frases con cifras, la descripción de la empresa o la trayectoria del invitado, presumir resultados, tecnicismos, y preguntas del entrevistador que no sean la del título.
4. **Arma el avance con 5 a 8 momentos.** Abre con el golpe de vida o con la convicción más fuerte. En medio, la pregunta del título. Cierra con algo que quede abierto. La duración que salga está bien (45 a 90 segundos); no lo alargues ni lo aprietes, y no pegues las frases tan juntas que suenen atropelladas.
5. **En un podcast de negocios, escoge las partes donde el invitado habla de la persona y no del negocio**: lo que pensaba, lo que le costó, el hábito, el miedo. Deja las cifras y el método para adentro del episodio.
6. **Marca dónde debería empezar la plática.** Propón que después de la cortinilla vaya la primera pregunta de fondo o la razón personal de Jorge para invitar a esa persona, y que el saludo largo se recorte. El primer capítulo de la descripción debe llevar la promesa, no «Saludo».
7. **Entrega para revisión**: el texto del avance frase por frase, con el segundo de cada una, el tipo de momento y por qué se escogió. La decisión final es de una persona.

## 8. Lo que sigue abierto

- **Probarlo.** Armar el avance de los siguientes episodios con estas reglas y comparar su minuto 2 y su minuto 10 orgánicos contra 0.51 y 0.41, que es lo normal de 2026. Con 6 a 8 episodios ya se ve si se mueve.
- **Si recortar el saludo sube la retención.** Los datos solo muestran que la gente se lo brinca.
- **Si los picos de YouTube sirven para escoger clips de Facebook.**
- **El porcentaje de clics de la miniatura** no viene por la API. Sin él no se puede saber cuánto del resultado de un episodio es por la miniatura y el título, y cuánto por la intro.
- **Por qué baja el porcentaje visto** año con año (29 en 2022, 27 en 2024, 23 en 2026) si el minuto 10 se mantiene igual. Los videos nuevos llevan menos tiempo publicados, pero no se ha separado ese efecto.
- La curva no deja ver adentro del avance: no se sabe en qué frase exacta se va la gente.
