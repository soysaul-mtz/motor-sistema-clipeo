import re, unicodedata
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
TEMAS = {
 'Pareja/Infidelidad': r'espos|marido|pareja|infiel|divorci|matrimoni|novi|hombre|mujer|ex |enamor|casad|amante|orgas|sexo',
 'Hijos/Crianza': r'hij|nin|crianza|padre ausente|mama|papa|bebe|adolesc|roblox|pijamad',
 'Salud/Cuerpo': r'dorm|comer|comida|diabet|salud|cancer|c4nc|cuerpo|rodilla|magnesio|cafe|ayuno|agua|vejez|juventud|envejec|cabello|piel|corazon|doctor|enferm|alimento|azucar|grasa|peso|gym|ejercicio|despiert|anos|vivir|vivas|dures|ojos|medicament|estren|pan dulce|cerebro|memoria|estomag|higado|ri[nñ]on|colesterol|presion|hormona|vitamina|dieta|cuerpo|longev|sangre|dolor',
 'Dinero/Pobreza': r'dinero|pobre|rico|millonari|deuda|ahorr|invert|inversion|tarjeta|credito|lujo|carro|negocio|vender|empresa|emprend|trabaj|sueldo|abundan',
 'Espiritual/Místico': r'dios|brujeria|ritual|energia|atraccion|universo|alma|espirit|constelac|yoga',
 'Adicciones/Crimen': r'drog|dr0g|adicc|ad1cc|carcel|narco|cigarr|alcohol|asesin|secuestr|robo|psicopat',
 'Psicología/Felicidad': r'feliz|felicidad|socializ|soledad|ansiedad|estres|depresi|mente|ego|autoestima|te amo|amor propio|puntual|10 minutos',
 'Historia de vida': r'^(me |mi |perdi|deje|termine|fui |as[ií] me|cuando yo|nunca pense)',
}
def tema(t):
    n=norm(t)
    for k,p in TEMAS.items():
        if re.search(p,n): return k
    return 'Otro'
def patron(t):
    n=norm(t).strip()
    if re.match(r'^(no |nunca |deja de |evita|cuidado|ten cuidado|alejate)',n): return 'Prohibición/Advertencia'
    if re.search(r'\b\d+\b',n): return 'Número/Lista'
    if re.match(r'^(como|por que|que |cual|cuanto|sabias)',n) or '?' in t: return 'Pregunta/Cómo'
    if re.match(r'^(me |mi |perdi|deje|termine|fui |asi me|yo )',n): return 'Confesión 1a persona'
    if re.search(r'pobre|rico|millonari',n): return 'Pobre vs Rico'
    if re.match(r'^(esto|asi|por esto|lo que|el secreto|la verdad|la verdadera|el mejor|el peor|lo peor)',n): return 'Revelación'
    return 'Afirmación tajante'
