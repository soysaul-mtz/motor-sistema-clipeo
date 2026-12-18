# Informe 5 — Qué frase retiene y dónde cortar (retención real de Sinergéticos)

Base: **530 reels** de Sinergéticos 1+1=3 (310 de podcast de ene–sep 2026 + 220 clips con headline de oct–nov 2026),
cada uno con su **curva de retención** de Meta cruzada con su **transcripción por segundo** (whisper).
Scripts: `meta/retencion_texto.py` → `meta/retencion_texto.json`, y `meta/frases_tipo.py`.

## 1. El número que manda: cuánta gente sigue en el segundo 10

Curva típica: en el seg 1 sigue el 98 %, en el seg 3 el 91 %, en el **seg 10 el 44 %**, en el seg 30 el 24 %.
**Entre el segundo 3 y el 10 se va casi la mitad del público.** Esa ventana define el reel.

| Duración | Seg 10 con < 35 % | 35–50 % | **≥ 50 %** |
|---|---|---|---|
| Hasta 60 s | 3,571 plays (0 pasaron 100 K) | 6,664 (0) | **18,157 (los 10 que pasaron 100 K)** |
| 60–150 s | 1,751 (0) | 2,957 (0) | **11,763 (los 9 que pasaron 100 K)** |
| Más de 150 s | 2,287 (0) | 4,593 (2) | **15,637 (6 de 8)** |

**De los 27 reels que pasaron 100 mil plays, 25 tenían a la mitad o más del público en el segundo 10.**
Meta de cada clip: **≥ 50 % en el segundo 10.**

> Corrección al dato anterior ("más de 95 % en el seg 3 = 10× más probable"): con los 530 reels la ventaja real
> es de unas 5×, y se mezcla con la duración (en videos largos Meta da un punto de la curva cada ~6 s y el
> seg 3 sale menos preciso). El segundo 10 es la medida confiable.

## 2. Qué tipo de frase hace que se vayan más o menos de lo normal

Se comparó la caída de cada frase contra la caída normal en ese momento del video (reels de hasta 160 s).

| Tipo de frase | Efecto |
|---|---|
| **Dinero concreto** (deudas, tarjeta, sueldo, casa, pesos, dólares) | **retiene mejor que nada** |
| **Número o dato** ("45 años", "el 99 %", "5,000 dólares") | retiene |
| **Historia propia** ("mi mamá tuvo…", "a los 27 me diagnostican…") | retiene |
| Salud / cuerpo | un poco peor que lo normal |
| "Pero / no es… es" (contraste largo) | peor |
| Muletillas ("o sea", "este", "bueno", "¿no?") | peor |
| "Tú / te" en abstracto | peor |
| **Preguntas a la mitad** (el entrevistador interrumpe) | **mucho peor** |
| **Abstracto** (abundancia, energía, universo, éxito, conciencia) | **la que más espanta** |

Además: **las partes con frases cortas y pausas pierden más gente que las de habla seguida.**
Donde el invitado habla de corrido, la gente se queda.

Donde más se va la gente (las caídas más fuertes de los 530): **saludos y vlogs** ("Familia, gracias por votar…",
"estamos comprando bicicletas…", "vamos a la liberación de tortugas") y frases sueltas sin contexto.

## 3. El arranque: el título tiene que ser lo primero que se oye

| El título… | Plays (mediana) | % que pasó 100 K |
|---|---|---|
| no aparece en lo que se dice en los primeros 4 s | 4,511 | 3.5 % |
| **aparece (parcial o completo)** | **6,300** | **6–8 %** |

Los mejores clips recientes arrancan **diciendo el título**:
- "Nunca mires algo que no quieres que te pase" → arranca: *"Es decir, nunca mires algo que no quieres que te pase."* (**360 K**)
- "La IA no tiene a Dios en la ecuación" → *"A.I. no tiene a Dios en la ecuación…"* (**285 K**)
- "No veo tele desde hace 15 años" → *"Yo hace 15 años no veo tele. ¿En serio?"* (**146 K**)
- "La mayor mentira de bienes raíces" → *"¿Cuánto tiempo en bienes raíces? 45 años nada más."* (**285 K**)

Los peores clips recientes (menos de 1,400 plays) arrancan con **contexto o biografía**:
*"Desde muy temprana edad…"*, *"En Estados Unidos hay lo que se llama el MLS…"*, *"Me acuerdo, las primeras entrevistas…"*,
*"Vamos a ver, es una experiencia única…"*. Todos tienen menos del 40 % en el seg 10.

Los más grandes de 2026 (para referencia): *"Hábitos que te mantienen pobre es gastar todo"* 18 s → **5.6 M**;
*"Mi mamá tuvo cáncer fase 3"* 59 s → **2.5 M**; *"¿Cuál es el camino para dejar la pobreza? Mira…"* 34 s → **2.2 M**;
*"Tengo 45 años que no me tomo una gota de alcohol"* 43 s → **1.3 M**.
Patrón: **la conclusión primero, con un número o una confesión, y sin presentación.**

## 4. Duración: dos tipos de clip, nada en medio

| Duración | Plays (mediana) | Tiempo visto promedio | % que pasó 100 K |
|---|---|---|---|
| **Hasta 60 s** | **7,100–7,500** | 6–10 s | **8–12 %** |
| 60–90 s | 2,452 | 10 s | **1.9 %** ← la peor zona |
| 90–150 s | 3,583 | 14 s | 5.6 % |
| **150–240 s** | **7,821** | **24 s** | 3 % |
| Más de 240 s | 4,708 | 22 s | 6.8 % |

- **Corto (20–60 s):** es el que más alcance trae. Sirve para "jalar" la página (el arrastre del Informe 3).
- **Largo (2:30–4 min):** casi el mismo alcance y **más del doble de tiempo visto**, que es lo que Facebook paga.
  Es el formato de octubre–noviembre que subió las ganancias.
- **Evitar 60–90 s:** ni alcanza como corto ni retiene como largo.
- Que el clip termine en frase completa o cortado **no cambia nada** (ni plays ni repeticiones). No vale la pena alargar por eso.

## 5. Reglas del clipeador (versión 2, con datos de retención)

Para cada momento candidato del podcast:

1. **Arranque = título.** La primera frase (0–4 s) tiene que decir lo mismo que el headline: la conclusión, el número o la
   confesión. Si el invitado lo dice a la mitad, **se corta desde ahí** (o se sube esa frase al inicio).
2. **Nada de contexto antes del gancho:** fuera saludos, "me acuerdo", "desde muy pequeño", "bueno, mira", y fuera la pregunta
   larga del entrevistador. Si la pregunta es corta y la respuesta tajante llega en el seg 2, sí se deja.
3. **Del seg 3 al 10 tiene que venir algo concreto:** un número, una cantidad de dinero o la historia propia.
   Si en esos segundos hay una idea abstracta (abundancia, energía, universo), el clip se descarta o se recorta.
4. **Quitar del cuerpo** las preguntas del entrevistador que interrumpen, las muletillas y las pausas; dejar al invitado de corrido.
5. **Dos cortes por momento:** uno de 20–60 s (alcance) y uno de 2:30–4 min (dinero). **Nunca de 60–90 s.**
6. **Prioridad de temas en esta página:** dinero concreto (deudas, tarjetas, casa, sueldo), historias personales fuertes
   (enfermedad, pareja, alcohol) y "lo que nadie te dice" de un oficio. Lo abstracto/espiritual solo si arranca con número o confesión.
7. **Medir cada clip publicado:** % en el segundo 10 a las 48 h (con `meta/descargar.py`). ≥ 50 % = formato ganador, sacar
   otra variante; < 35 % = revisar el arranque.

## Límites

- Meta no da ganancias por reel, solo por día de la página; lo del "dinero" en largos se apoya en el tiempo visto y en el
  aumento de octubre–noviembre (Informe 4), no en el pago de cada reel.
- Los efectos por tipo de frase son tendencias (la caída de cada frase depende también del invitado y del tema).
