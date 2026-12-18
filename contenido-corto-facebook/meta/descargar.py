"""Baja todos los reels de una página con retención y métricas. Token: Llavero meta-graph-token."""
import os, sys, json, time, subprocess, urllib.request, urllib.parse
G = 'https://graph.facebook.com/v25.0'
T = subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', 'meta-graph-token', '-w'], capture_output=True, text=True).stdout.strip()
PAGINA = sys.argv[1]
MET = 'blue_reels_play_count,fb_reels_total_plays,fb_reels_replay_count,post_video_avg_time_watched,post_video_view_time,post_video_retention_graph,post_video_followers,post_video_social_actions'

def http(url, data=None):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(url, data=data, timeout=120))
        except urllib.error.HTTPError as e:
            r = json.load(e)
            if r.get('error', {}).get('code') in (4, 17, 32, 613):
                time.sleep(60); continue
            return r
        except Exception:
            time.sleep(10)
    return {}

pg = next(p for p in http(f"{G}/me/accounts?fields=id,name,access_token&limit=100&access_token={T}")['data'] if p['name'] == PAGINA)
# token de página permanente (Llavero meta-page-token-sinergeticos); si no hay, el que da /me/accounts
PT = subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', 'meta-page-token-sinergeticos', '-w'], capture_output=True, text=True).stdout.strip() or pg['access_token']
salida = f"{PAGINA.replace(' ', '_').replace('+', '').replace('=', '')}.json"
videos = []
url = f"{G}/{pg['id']}/video_reels?fields=id,title,description,created_time,length,permalink_url&limit=100&access_token={PT}"
while url:
    d = http(url)
    videos += d.get('data', [])
    url = d.get('paging', {}).get('next')
    print('lista', len(videos), flush=True)

for i in range(0, len(videos), 50):
    lote = videos[i:i + 50]
    batch = [{'method': 'GET', 'relative_url': f"{v['id']}/video_insights?metric={MET}"} for v in lote]
    r = http(G, data=urllib.parse.urlencode({'access_token': PT, 'batch': json.dumps(batch)}).encode())
    for v, res in zip(lote, r if isinstance(r, list) else []):
        try:
            for m in json.loads(res['body']).get('data', []):
                v[m['name']] = m['values'][0]['value']
        except Exception:
            pass
    json.dump(videos, open(salida, 'w'), ensure_ascii=False)
    print('métricas', min(i + 50, len(videos)), '/', len(videos), flush=True)
print('LISTO', salida, len(videos), flush=True)
