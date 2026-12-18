"""Qué tipo de frase retiene o espanta: caída de cada frase contra la caída normal en ese momento del video.

Usa retencion_texto.json (salida de retencion_texto.py). Solo reels ≤160 s (curva con un punto cada ≤4 s).
"""
import json, re, statistics as st
from collections import defaultdict
from pathlib import Path

F = json.load(open(Path(__file__).parent / 'retencion_texto.json'))
banda = lambda t: next(b for b in (10, 20, 40, 80, 1e9) if t < b)

frases = [x | {'dur': f['dur'], 'plays': f['plays']} for f in F if f['dur'] <= 160 for x in f['frases']]
normal = defaultdict(list)
for x in frases:
    normal[banda(x['ini'])].append(x['caida_s'])
normal = {b: st.median(v) for b, v in normal.items()}
for x in frases:
    x['exceso'] = x['caida_s'] - normal[banda(x['ini'])]

TIPOS = {
    'historia/caso (yo, mi mamá, un día, cuando…)': r'\b(un día|una vez|cuando yo|mi (mamá|papá|esposa?|hij[oa]s?|abuel[oa]|herman[oa])|me (pasó|dijo|diagnostic)|tenía \d+|a los \d+)\b',
    'número o dato': r'\d|\b(por ciento|millones?|mil|años)\b',
    'pregunta': r'¿|\?',
    'tú directo (tú, tu, te)': r'\b(tú|tus?|te)\b',
    'contraste (pero, no es… es)': r'\b(pero|sin embargo|no es .* es|en realidad|la verdad)\b',
    'muletilla (o sea, este, eh, bueno, ¿no?)': r'\b(o sea|este|eh|bueno|pues|ajá|¿no\?)\b',
    'abstracto (abundancia, energía, universo, éxito)': r'\b(abundancia|energía|universo|éxito|conciencia|propósito|plenitud|vibra)\b',
    'dinero concreto (deuda, tarjeta, sueldo, casa)': r'\b(deudas?|tarjeta|sueldo|salario|casa|renta|crédito|pesos|dólares|lana)\b',
    'cuerpo/salud': r'\b(cáncer|diabetes|azúcar|corazón|cuerpo|enferm|comer|dormir|alcohol)\b',
    'pareja/sexo/infidelidad': r'\b(pareja|espos[oa]|novi[oa]|infiel|infidelidad|sexo|casar|divorci)\b',
    'risa/reacción': r'\b(jaja|jajaja|ríe|risas)\b|\[',
}
print(f"Caída normal por momento (% del público que se va por segundo): " +
      ', '.join(f"<{int(b) if b < 1e9 else '∞'}s {v * 100:.2f}%" for b, v in sorted(normal.items())))
print(f"\n{'tipo de frase':50}{'n':>6}{'exceso %/s':>12}{'  (negativo = retiene mejor de lo normal)'}")
res = []
for k, rx in TIPOS.items():
    g = [x['exceso'] for x in frases if re.search(rx, x['txt'].lower())]
    if len(g) >= 20:
        res.append((st.mean(g), k, len(g)))
for m, k, n in sorted(res):
    print(f"{k:50}{n:>6}{m * 100:12.3f}")
largo = defaultdict(list)
for x in frases:
    largo[min(len(x['txt'].split()) // 4 * 4, 12)].append(x['exceso'])
print('\nPalabras por frase (segmento whisper):', {k: round(st.mean(v) * 100, 3) for k, v in sorted(largo.items())})
