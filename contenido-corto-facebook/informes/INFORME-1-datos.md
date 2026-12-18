# Informe 1 — Qué monetiza y qué se hace viral (datos 2023–2026)

Fuentes: hojas "VIDEOS VIRALES" y "VIRALES ACTUALES 2025" (copias en `datos/`).
Base principal: **6,000 videos monetizados de Facebook (Jorge Serratos, ene–dic 2025)**,
693 M de vistas, **$58,466 USD**. Scripts para repetir el análisis en `analisis/`.

## 1. Cuánto paga Facebook por vista

| | RPM (USD por 1,000 vistas) |
|---|---|
| Facebook (promedio) | **$0.08** |
| YouTube (episodios, hoja "Virales YT") | **$1.34** (≈16× más) |

En Facebook el dinero sale de **volumen enorme**: un video necesita ~12 M de vistas para pasar de $1,000.

## 2. El dinero está concentrado en pocos videos

- Los **100 mejores videos = 54 %** de todo el ingreso; los 300 mejores = 77 %.
- **3,426 de 6,000 videos (57 %) ganaron menos de $1.**
- Conclusión: no gana el que sube más, gana el que saca más "tiros ganadores". El sistema de clipeo
  tiene que generar **variantes del mismo momento** (diferente gancho/título/duración) y dejar que el
  algoritmo elija, no subir 20 momentos mediocres.

## 3. Duración: los de 3–5 minutos pagan más por vista

| Duración | Videos | RPM | USD por video |
|---|---|---|---|
| < 30 s (Reel) | 690 | 0.080 | 9.41 |
| 30–59 s (Reel) | 2,070 | 0.082 | 6.83 |
| 1:30–2 min | 27 | 0.107 | 38.16 |
| 2–3 min | 2,168 | 0.070 | 9.56 |
| **3–5 min** | 845 | **0.127** | **15.37** |
| 10 min + | 85 | 0.114 | 22.80 |

- 3–5 min paga **~60 % más por vista** que un reel corto. Explicación: en videos de 3 min o más
  Facebook mete anuncio a mitad (≈ segundo 45). Si la gente se va antes del anuncio, no se cobra.
- Los reels cortos sí traen los picos de alcance (el #1 en vistas es un reel de 56 s con 15.8 M),
  pero pagan menos por vista.
- **Estrategia:** de cada momento sacar 2 cortes: un reel corto (alcance/seguidores) y una versión de
  3–5 min (dinero), con el gancho bien arriba y algo que retenga **pasando el segundo 45**.

## 4. Temas: salud gana 5× más por video que dinero

| Tema | Videos | USD por video | RPM | % videos > $50 |
|---|---|---|---|---|
| **Salud / cuerpo / longevidad** | 544 | **$31.35** | **0.108** | 9.7 % |
| **Hijos / crianza** | 539 | $19.66 | 0.070 | 9.1 % |
| **Pareja / infidelidad** | 565 | $14.59 | 0.084 | 5.8 % |
| Psicología / felicidad | 226 | $7.86 | 0.066 | 2.7 % |
| Dinero / pobreza | 1,039 | $6.59 | 0.078 | 2.3 % |
| Espiritual / místico | 188 | $4.96 | 0.096 | 3.2 % |
| Historia de vida | 107 | $4.66 | 0.098 | 3.7 % |

- **Dinero/pobreza es lo que más se publica (1,039) y de lo que menos gana por video.**
- Salud paga mejor por vista (anunciantes de salud pagan más) **y** se viraliza más.
- Prioridad al clipear un podcast: 1) salud/longevidad, 2) hijos, 3) pareja. Dinero solo si el momento es muy fuerte.

## 5. Títulos que funcionan

| Tipo de título | USD por video |
|---|---|
| **Número / lista** ("3 cosas que debes evitar en tu vejez") | **$36.74** |
| Revelación ("La verdadera clave para…", "Lo peor que…") | $17.05 |
| Prohibición / advertencia ("No dejes que tus hijos…") | $11.10 |
| Pobre vs rico ("Es de pobres…") | $9.06 |
| Pregunta / "Cómo…" | $7.59 |
| Afirmación tajante genérica | $7.02 |

Top 10 en ingresos:
1. 3 cosas que debes evitar en tu vejez — $2,264 (182 s)
2. La verdadera clave para la juventud — $1,417 (reel 56 s)
3. Las mujeres necesitan 20 minutos para estar listas — $940 (reel 29 s)
4. Cómo saber si estás siendo un padre ausente — $882 (reel 28 s)
5. La diabetes se puede curar en 15 días — $844 (194 s)
6. Lo peor que puedes darle de comer a tus hijos — $721 (159 s)
7. Se puede curar la diabetes sin medicamentos — $689 (268 s)
8. Lo que hace que dures más de 100 años — $606 (reel 35 s)
9. Los ojos comienzan a fallar a los 40 — $602 (185 s)
10. Lo que tu cabello sabe sobre ti — $559 (143 s)

Patrón común: **beneficio o amenaza sobre el propio cuerpo / los propios hijos**, con una
promesa concreta (número, edad, "la clave", "lo peor"). Le habla a una persona de 35–60 años.

## 6. Resubir lo mismo ya no sirve

- En el primer semestre de 2025, **1,004 títulos se subieron 2 o más veces**.
- Casi siempre **solo una versión gana**: "3 cosas…" $2,264 / $709 / $127; "La verdadera clave…" $1,417 / $1.
- Con la regla nueva de Meta (abajo), los duplicados además **bajan el alcance de toda la página**.
- Lo que sí vale: **variantes reales** (otro gancho, otro corte, otra duración), no la misma subida con otro título.

## 7. Reglas nuevas de Facebook (marzo 2026)

Fuente oficial: [Meta — Rewarding Original Creators on Facebook](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)

- **Original** = grabado o producido por el dueño de la página. El podcast propio cuenta como original. ✅
- **No original** (le bajan alcance): resubir contenido que la página no creó, duplicados, o cambios
  menores como **poner bordes, solo agregar subtítulos o cambiar la velocidad**.
- Si una página publica **principalmente** contenido no original → no recomendable y **desmonetizada**.
- Riesgo para nosotros: subir **el mismo clip en varias páginas** o resubirlo con cambios mínimos.
  Cada página y cada variante tiene que tener **edición propia de verdad** (corte, gancho, estructura).
- Las métricas de reels **no cuentan** para el requisito de minutos de los anuncios in‑stream
  (dato de guías externas, no confirmado por Meta).

## 8. Lo que estos datos NO dicen (y necesitamos de Meta)

Las hojas tienen vistas e ingresos, pero **no retención**. Para clipear "por retención" necesitamos,
cuando se conecte la cuenta de Meta: curva de retención por video, tiempo promedio de visualización y
% que pasa el segundo 3 / el anuncio. Con eso se puede medir qué ganchos retienen, no solo cuáles se ven.

## 9. Siguiente paso: los videos

Carpeta de Drive (de la cuenta de Jorge), por mes, con el editor al final del nombre
(Sam, Jenn, RAY, CLIPS, Itzel, J-) y ✅ en algunos. Plan:
- De cada video: **solo los primeros 15 s** → transcripción del gancho + 3 cuadros (0 s, 3 s, 8 s).
  No se guardan completos.
- Videos completos solo de los ~10 que más ganaron, para ver la estructura entera.
- Cruzar cada gancho con su ingreso → biblioteca de ganchos ganadores para el clipeador.
