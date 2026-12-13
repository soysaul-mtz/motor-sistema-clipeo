"""Ene–sep 2024 (ventana de mayor monetización). Historial de una página (sinergeticos | js): serie diaria de la página + todos los reels/videos con métricas."""
import os, sys, json, time, subprocess, urllib.request, urllib.parse, datetime as dt
G = 'https://graph.facebook.com/v25.0'
PAGINAS = {  # tokens de página del usuario de sistema WP API (no caducan)
    'sinergeticos': ('112343994446588', 'meta-page-token-sinergeticos-ws', ''),
    'js': ('116448309978756', 'meta-page-token-jorgeserratos', 'js_'),
}
PID, LLAVE, PRE = PAGINAS[sys.argv[1] if len(sys.argv) > 1 else 'sinergeticos']
PT = subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', LLAVE, '-w'], capture_output=True, text=True).stdout.strip()
MET_VIDEO = 'blue_reels_play_count,fb_reels_total_plays,fb_reels_replay_count,post_video_avg_time_watched,post_video_view_time,post_video_retention_graph,post_video_followers,post_video_social_actions'
MET_PAGINA = ['page_follows', 'page_daily_follows_unique', 'page_daily_unfollows_unique', 'page_media_view', 'page_views_total', 'monetization_approximate_earnings', 'content_monetization_earnings']
INICIO, FIN = dt.date(2024, 1, 1), dt.date(2024, 10, 1)  # ventana de mayor monetización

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

def ventanas(dias):
    a = INICIO
    while a < FIN:
        b = min(a + dt.timedelta(days=dias), FIN)
        yield a, b
        a = b

# 1) serie diaria de la página
serie = {}
for m in MET_PAGINA:
    for a, b in ventanas(90):
        d = http(f"{G}/{PID}/insights?" + urllib.parse.urlencode(dict(metric=m, period='day', since=a, until=b, access_token=PT)))
        for item in d.get('data', []):
            for v in item['values']:
                serie.setdefault(v['end_time'][:10], {})[m] = v['value']
    print('serie', m, flush=True)
json.dump(serie, open(PRE + '2024_historial_pagina.json', 'w'), ensure_ascii=False)

# 2) todos los reels por mes
videos, vistos = [], set()
for a, b in ventanas(30):
    url = f"{G}/{PID}/video_reels?" + urllib.parse.urlencode(dict(fields='id,title,description,created_time,length,permalink_url', limit=100, since=a, until=b, access_token=PT))
    while url:
        d = http(url)
        for v in d.get('data', []):
            if v['id'] not in vistos:
                vistos.add(v['id']); videos.append(v)
        url = d.get('paging', {}).get('next')
    print('lista hasta', b, len(videos), flush=True)
for i in range(0, len(videos), 50):
    lote = videos[i:i + 50]
    r = http(G, data=urllib.parse.urlencode({'access_token': PT, 'batch': json.dumps([{'method': 'GET', 'relative_url': f"{v['id']}/video_insights?metric={MET_VIDEO}"} for v in lote])}).encode())
    for v, res in zip(lote, r if isinstance(r, list) else []):
        try:
            for m in json.loads(res['body']).get('data', []):
                v[m['name']] = m['values'][0]['value']
        except Exception:
            pass
    if i % 500 == 0:
        json.dump(videos, open(PRE + '2024_historial_reels.json', 'w'), ensure_ascii=False)
        print('métricas', i + len(lote), '/', len(videos), flush=True)
json.dump(videos, open(PRE + '2024_historial_reels.json', 'w'), ensure_ascii=False)
print('HISTORIAL LISTO', len(serie), 'días', len(videos), 'reels', flush=True)
