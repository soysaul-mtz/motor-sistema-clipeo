"""Ganancias diarias de 3 años (Meta guarda la serie de la página más tiempo que las métricas por video)."""
import os, json, subprocess, urllib.request, urllib.parse, datetime as dt
PAGINAS = {'js': ('116448309978756', 'meta-page-token-jorgeserratos'), 'sinergeticos': ('112343994446588', 'meta-page-token-sinergeticos-ws')}
out = {}
for nom, (pid, llave) in PAGINAS.items():
    pt = subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', llave, '-w'], capture_output=True, text=True).stdout.strip()
    a, fin = dt.date(2023, 11, 1), dt.date.today() + dt.timedelta(days=1)
    while a < fin:
        b = min(a + dt.timedelta(days=90), fin)
        q = urllib.parse.urlencode(dict(metric='monetization_approximate_earnings', period='day', since=a, until=b, access_token=pt))
        for m in json.load(urllib.request.urlopen(f"https://graph.facebook.com/v25.0/{pid}/insights?{q}", timeout=120)).get('data', []):
            for v in m['values']:
                out.setdefault(nom, {})[v['end_time'][:10]] = v['value']
        a = b
json.dump(out, open('ganancias_3_anos.json', 'w'))
for nom, s in out.items():
    print(nom)
    meses = {}
    for d, v in s.items(): meses[d[:7]] = meses.get(d[:7], 0) + (v or 0)
    for m in sorted(meses): print(' ', m, round(meses[m]))
