import sys, re, unicodedata, statistics as st
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cargar import fb
def n(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
x = fb('+Monetizados FACEBOOK JS 01-06', '2025-1') + fb('+Monetizados FACEBOOK JS 07-12', '2025-2')
RASGOS = {
 'Le habla a "tú/tus"': r'\b(tu|tus|te|ti)\b',
 'Menciona hijos/niños': r'\bhij|\bnin',
 'Edad o años concretos': r'\b\d+ (anos|años)|\ba los \d+|vejez|jubil',
 'Número': r'\d|\b(tres|cuatro|cinco|siete|diez|cien)\b',
 'Absoluto (nunca/siempre/todos/nadie)': r'\b(nunca|siempre|todos|todas|nadie|jamas)\b',
 'Superlativo (lo peor/el mejor/la clave/el secreto)': r'\b(lo peor|el peor|la peor|el mejor|la mejor|lo mejor|la clave|el secreto|la verdadera|el error|el gran error|lo que)\b',
 'Prohibición (no/deja de/evita)': r'^(no |nunca |deja de|evita|cuidado|ten cuidado)',
 'Enfermedad nombrada': r'diabet|cancer|c4nc|alzheim|demencia|miop|gastritis|estren|presion|colesterol',
 'Cuerpo/órgano': r'ojos|cabello|rodilla|cerebro|cuerpo|piel|corazon|estomag|intestin|sangre',
 '"Pobre/rico"': r'pobre|rico|millonari',
 'Dios/energía/universo': r'dios|energia|universo|ley de|brujer|ritual',
 'Pregunta "¿...?"': r'\?',
 'Primera persona (me/mi/yo)': r'^(me |mi |yo |deje|perdi|fui )',
}
base = sum(r['ing'] for r in x) / len(x)
print(f'promedio general: ${base:.2f} por video, {len(x)} videos\n')
print(f"{'rasgo del headline':52}{'con':>6}{'$/vid con':>11}{'$/vid sin':>11}{'x':>6}")
for k, p in RASGOS.items():
    con = [r for r in x if re.search(p, n(r['titulo']))]; sin = [r for r in x if not re.search(p, n(r['titulo']))]
    a = sum(r['ing'] for r in con) / len(con); b = sum(r['ing'] for r in sin) / len(sin)
    print(f'{k:52}{len(con):6}{a:11.2f}{b:11.2f}{a/b:6.1f}')
print('\nlargo del headline (palabras):')
for lo, hi in [(1, 4), (5, 6), (7, 8), (9, 10), (11, 40)]:
    g = [r for r in x if lo <= len(r['titulo'].split()) <= hi]
    print(f'  {lo}-{hi}: {len(g)} videos  ${sum(r["ing"] for r in g)/len(g):.2f}/video')
