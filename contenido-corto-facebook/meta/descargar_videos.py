"""Ene–sep 2024 por /videos (trae reels Y videos normales; /video_reels dejaba fuera los de JS de ene–mar).
Guarda todas las métricas que dé cada video (sin filtro), incluidas reacciones por tipo."""
import os, sys, json, time, subprocess, urllib.request, urllib.parse, datetime as dt
G = 'https://graph.facebook.com/v25.0'
PAGINAS = {'sinergeticos': ('112343994446588', 'meta-page-token-sinergeticos-ws', ''), 'js': ('116448309978756', 'meta-page-token-jorgeserratos', 'js_')}
PID, LLAVE, PRE = PAGINAS[sys.argv[1]]
PT = subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', LLAVE, '-w'], capture_output=True, text=True).stdout.strip()
INICIO = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else dt.date(2024, 1, 1)
FIN = dt.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else dt.date(2024, 10, 1)
NOM = sys.argv[4] if len(sys.argv) > 4 else '2024'

def http(url, data=None):
    for _ in range(6):
        try:
            return json.load(urllib.request.urlopen(url, data=data, timeout=120))
        except urllib.error.HTTPError as e:
            r = json.load(e)
            if r.get('error', {}).get('code') in (1, 2, 4, 17, 32, 613):
                time.sleep(60); continue
            return r
        except Exception:
            time.sleep(15)
    return {}

from concurrent.futures import ThreadPoolExecutor
# tramos de 1 día (rápidos: una sola página cada uno), 4 a la vez
def un_dia(dia):
    url = f"{G}/{PID}/videos?" + urllib.parse.urlencode(dict(fields='id,title,description,created_time,length,permalink_url', limit=100, since=dia, until=dia + dt.timedelta(days=1), access_token=PT))
    sal, vueltas = [], 0
    while url and vueltas < 6:
        d = http(url); pag = d.get('data', []); sal += pag; vueltas += 1
        if 'error' in d or not d:
            print('ERROR', dia, str(d.get('error', ''))[:120], flush=True)
        url = d.get('paging', {}).get('next') if len(pag) == 100 else None
    return dia, sal
dias = [INICIO + dt.timedelta(days=i) for i in range((FIN - INICIO).days)]
videos, vistos = [], set()
with ThreadPoolExecutor(4) as ex:
    for dia, sal in ex.map(un_dia, dias):
        for v in sal:
            if v['id'] not in vistos:
                vistos.add(v['id']); videos.append(v)
        if dia.day in (1, 11, 21):
            print('lista hasta', dia, len(videos), flush=True)
json.dump(videos, open(PRE + NOM + '_videos_lista.json', 'w'), ensure_ascii=False)
print('LISTA COMPLETA', len(videos), flush=True)
for i in range(0, len(videos), 50):
    lote = videos[i:i + 50]
    r = http(G, data=urllib.parse.urlencode({'access_token': PT, 'batch': json.dumps([{'method': 'GET', 'relative_url': f"{v['id']}/video_insights"} for v in lote])}).encode())
    for v, res in zip(lote, r if isinstance(r, list) else []):
        try:
            cuerpo = json.loads(res['body'])
            if 'error' in cuerpo:
                v['error'] = cuerpo['error'].get('message', '')[:120]
            for x in cuerpo.get('data', []):
                v[x['name']] = x['values'][0]['value']
        except Exception as e:
            v['error'] = str(e)[:120]
    if i % 500 == 0:
        print('métricas', i, '/', len(videos), flush=True)
        json.dump(videos, open(PRE + NOM + '_videos.json', 'w'), ensure_ascii=False)
json.dump(videos, open(PRE + NOM + '_videos.json', 'w'), ensure_ascii=False)
print('VIDEOS LISTO', len(videos), flush=True)
