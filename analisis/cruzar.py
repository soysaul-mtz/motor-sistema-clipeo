import sys, re, json, unicodedata, difflib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cargar import fb
V = Path.home()/'Library/CloudStorage/GoogleDrive-CUENTA/Mi unidad/VIRALES 2025'

def clave(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'\.(mp4|mov)', '', s)
    s = re.sub(r'(\s*[-_]\s*(sam|jenn|ray|clips?|clllips|cllips|itzel|fer|j)\s*(\(\d\))?)+$', '', s)
    s = re.sub(r'^j\s*-\s*', '', s)
    s = s.replace('0', 'o').replace('1', 'i').replace('4', 'a').replace('$', 's').replace('@', 'a')
    return re.sub(r'[^a-z ]', '', s).strip()

if __name__ == '__main__':
    datos = {}
    for r in fb('+Monetizados FACEBOOK JS 01-06', '2025-1') + fb('+Monetizados FACEBOOK JS 07-12', '2025-2'):
        k = clave(r['titulo'])
        d = datos.setdefault(k, dict(titulo=r['titulo'], ing=0, vistas=0, ing_max=0, dur=r['dur'], tipo=r['tipo']))
        d['ing'] += r['ing']; d['vistas'] += r['vistas']
        if r['ing'] > d['ing_max']: d.update(ing_max=r['ing'], dur=r['dur'], tipo=r['tipo'])

    claves = list(datos)
    archivos = [p for p in V.rglob('*') if p.suffix.lower() in ('.mp4', '.mov') and 'Otras Cuentas' not in str(p)]
    res = []
    for p in archivos:
        k = clave(p.name)
        m = datos.get(k)
        if not m:
            c = difflib.get_close_matches(k, claves, n=1, cutoff=0.88)
            m = datos[c[0]] if c else None
        res.append(dict(archivo=str(p), mes=p.parent.name, aprobado=p.name.count('✅'),
                        editor=(re.search(r'[-_]\s*(Sam|Jenn|RAY|CLIPS?|Itzel|Fer)\b', p.name) or [None, 'J' if p.name.startswith('J') else '?'])[1],
                        **({k2: m[k2] for k2 in ('titulo', 'ing', 'vistas', 'dur', 'tipo')} if m else {})))
    json.dump(res, open(Path(__file__).parent/'cruce.json', 'w'), ensure_ascii=False, indent=1)
    con = [r for r in res if 'ing' in r]
    print('archivos', len(res), 'con datos de ingreso', len(con))
    import collections
    for e, n in collections.Counter(r['editor'] for r in res).most_common(): print(' editor', e, n)
    print('✅ con dato:', sum(1 for r in con if r['aprobado']), ' ✅ total:', sum(1 for r in res if r['aprobado']))
    for r in sorted(con, key=lambda r: -r['ing'])[:15]: print(f"{r['ing']:7.0f} {r['mes'][:8]:8} {Path(r['archivo']).name[:60]}")
