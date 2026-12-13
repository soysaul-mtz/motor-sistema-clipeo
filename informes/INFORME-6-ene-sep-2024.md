# Informe 6 — Enero a septiembre de 2024: la ventana de mayor monetización

> **CORREGIDO por el Informe 7 (24 nov 2026).** Este informe solo vio los reels cortos: la descarga dejaba fuera los clips
> de 2 a 12 minutos, que eran más de la mitad de lo publicado y el 93 % de los minutos vistos. Están mal: "Jorge Serratos
> no tenía videos de enero a marzo", "todo era corto, de 36–42 s" y los "$ por cada 1,000 plays". Las ganancias por mes y
> por día sí son correctas. Leer `INFORME-7-diagnostico-completo.md`.

Fuente: Meta Graph API (token de usuario de sistema WP API). Ganancias diarias de cada página + 5,223 reels
(2,162 de Jorge Serratos y 3,061 de Sinergéticos) con sus vistas y curva de retención.
Datos: `meta/ganancias_3_anos.json`, `meta/js_2024_historial_reels.json`, `meta/2024_historial_reels.json`.
Script: `meta/recap_2024.py`. "Plays" = reproducciones de reel. "r10" = % del público que sigue en el segundo 10.

## 1. Jorge Serratos (página de 7 M): $108,470 USD en 9 meses

| Mes | Reels | Plays totales | Plays típicos por reel | $ del mes | $ por cada 1,000 plays | r10 |
|---|---|---|---|---|---|---|
| Ene–mar | **0 reels** | — | — | $4,164 / $4,927 / $2,207 | — | — |
| Abr | 219 | 5.3 M | 3,533 | $7,263 | 1.38 | 0.49 |
| May | 340 | 8.1 M | 4,970 | $18,586 | 2.28 | 0.49 |
| **Jun** | 365 | **18.3 M** | **9,678** | **$30,091** | 1.64 | **0.52** |
| Jul | 396 | 13.7 M | 6,846 | $22,102 | 1.61 | 0.50 |
| Ago | 405 | 12.4 M | 6,027 | $15,145 | 1.22 | 0.48 |
| Sep | 437 | 4.9 M | 4,243 | $3,984 | 0.81 | 0.41 |

- **Semana pico: 3–9 de junio, $12,592.** Mejor día: **7 de junio, $3,244** (del 4 al 10 hubo 6 días de más de $1,200).
  Lo empujaron tres reels de los días 2 y 3: *"Cómo tener a un hombre exitoso"* (2.0 M), *"Soy dueña de Apple y de otras 600
  empresas"* (1.3 M) y *"Humano que no es agradecido está perdido"* (1.3 M), junto con 57 reels más en esos 4 días.
- **El reel más visto: 3.2 M** el 20 de agosto, *"En Estados Unidos trabajar 8 horas no es suficiente"* (48 s).
- Los reels de enero a marzo no existen en la API: en esos meses la página ganaba $70–$170 al día con videos que no son reel.
- **Septiembre cae a $3,984** con más reels que nunca (437): menos vistas por reel y r10 bajó de 0.49–0.52 a 0.41.

## 2. Sinergéticos (3.3 M): $37,829 USD, y se acaba en abril

| Mes | Reels | Plays totales | Plays típicos | $ del mes | $ por 1,000 plays | r10 |
|---|---|---|---|---|---|---|
| Ene | 333 | 6.7 M | 5,117 | $9,401 | 1.40 | 0.49 |
| **Feb** | 321 | **20.8 M** | 6,681 | $9,564 | 0.46 | **0.52** |
| Mar | 278 | 13.9 M | **13,186** | **$9,903** | 0.71 | 0.53 |
| Abr | 221 | 3.7 M | 8,878 | $6,578 | **1.76** | 0.47 |
| **May** | 264 | 2.0 M | 4,971 | **$539** | **0.27** | **0.37** |
| Jun | 401 | 2.6 M | 3,763 | $474 | 0.18 | 0.42 |
| Jul | 484 | 3.0 M | 2,669 | $474 | 0.16 | 0.41 |
| Ago | 464 | 2.2 M | 2,325 | $291 | 0.13 | 0.41 |
| Sep | 295 | 1.8 M | 2,549 | $606 | 0.34 | 0.42 |

- **Mejores días: 28 de febrero ($1,247) y 6 de marzo ($1,203).** El de febrero llegó 2 días después de un reel de **5.4 M**:
  *"La diferencia entre mi madre, mi hermano y yo"* (47 s). Los que más jalaron esos meses son personales o de pareja:
  *"Mi mamá tuvo una enfermedad y ya no la contaba"*, *"Mi ex me tenía miedo y me engañó"*, *"Ser madre soltera en México…"*, *"Compré un jet privado para ahorrar en vuelos"*, *"Debemos comer 2 veces al día"*.
- **En mayo la caída fue doble:** las vistas bajaron 5 veces (de 13.9 M a 2.0 M) y **cada 1,000 plays pasó de pagar $1.76 a $0.27**
  (6 veces menos). Con casi las mismas vistas de septiembre, el pago era la mitad de los $606.
- Antes de la caída de mayo el formato era igual al de después (reels de ~38 s, mismas etiquetas): el cambio no se ve en el formato.
- 1,947 de los 3,061 reels llevaban **"👉 Comenta la palabra…"** en el texto (50 % en febrero, 92 % en marzo). En marzo, el mes
  con más vistas por reel, 92 % tenían esa frase; antes de mayo los reels con la frase **sí** rendían más. **No se puede culpar a esa frase de la caída de mayo.**
  (JS nunca la usó.)

## 3. Lo que se repite en las dos páginas

1. **Todo era corto: duración típica de 36–42 s y ningún reel de más de 120 s.** Un 25–35 % duraba menos de 30 s.
2. **Volumen alto y constante:** JS pasó de 7 a **12–14 reels al día** de abril a agosto; Sinergéticos de 7 a 13–15.
3. **Retención en el segundo 10: 0.47–0.53 en los meses que pagaron; 0.37–0.42 en los que no.**
   Es el mismo umbral que salió en el Informe 5 con los datos de 2026 (≥ 50 % en el segundo 10). Los dos periodos coinciden.
4. **Tiempo visto promedio por reel: 10–13 segundos en los meses buenos, 6–8 en los malos.**
5. **Un solo reel grande jala a los demás:** el pico de cada página llegó 1–3 días después de un reel de 2–5 M, con 55–65 reels
   de acompañamiento publicados en esos mismos 4 días. La ganancia de un día se parece a lo publicado los 4 días anteriores (correlación 0.56 en JS y 0.60 en Sinergéticos).
6. **Lo que pagó por cada 1,000 plays varía mucho** (de $0.13 a $2.28). Las vistas solas no explican el dinero: febrero de
   Sinergéticos tuvo 20.8 M de plays con $9,564 y abril 3.7 M con $6,578.

## 4. Lo que NO sabemos

- **Por qué cayó Sinergéticos en mayo de 2024.** Los datos muestran que cayeron a la vez vistas, retención y pago por play, pero no la causa.
  Hay que mirar el **Panel profesional → Monetización** de esas fechas: si hubo un aviso de contenido no original o una restricción.
- **Qué eran los videos de JS de enero a marzo de 2024** (no son reels, la API ya no da sus métricas).
- **Las reglas de pago de 2024 no son las de hoy.** En 2024 no pagó ningún clip de más de 2 minutos; en octubre–noviembre de 2026 los clips de
  2:30 a 4 min son los que dejan más tiempo visto y suben las ganancias. Para el clipeador manda lo de 2026 (Informe 5);
  de 2024 se toma el **ritmo (volumen diario, arrastre de un viral) y la retención**, no la duración.
