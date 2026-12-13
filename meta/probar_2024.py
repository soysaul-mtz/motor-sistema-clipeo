"""Prueba qué métricas de página y qué listados responde la API para 2024."""
import os, sys, json, subprocess, urllib.request, urllib.parse
G = 'https://graph.facebook.com/v25.0'
P = {'sin': ('112343994446588', 'meta-page-token-sinergeticos-ws'), 'js': ('116448309978756', 'meta-page-token-jorgeserratos')}
def tok(l): return subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', l, '-w'], capture_output=True, text=True).stdout.strip()
def http(url):
    try: return json.load(urllib.request.urlopen(url, timeout=60))
    except urllib.error.HTTPError as e: return json.load(e)
    except Exception as e: return {'error': {'message': str(e)}}
MET = ['page_impressions', 'page_impressions_unique', 'page_impressions_organic_v2', 'page_impressions_viral', 'page_posts_impressions', 'page_posts_impressions_unique',
       'page_post_engagements', 'page_video_views', 'page_video_views_organic', 'page_video_views_unique', 'page_video_view_time', 'page_video_complete_views_30s',
       'page_video_views_10s', 'page_fans', 'page_fan_adds', 'page_fan_removes', 'page_actions_post_reactions_total', 'page_actions_post_reactions_like_total',
       'page_total_actions', 'page_consumptions', 'page_engaged_users', 'page_video_repeat_views', 'page_fans_country', 'page_fans_gender_age',
       'page_follows', 'page_daily_follows_unique', 'page_daily_unfollows_unique', 'content_monetization_earnings', 'monetization_approximate_earnings',
       'page_video_ad_break_earnings', 'page_video_ad_break_ad_impressions', 'page_daily_video_ad_break_earnings_by_crosspost_status', 'page_daily_video_ad_break_cpm_by_crosspost_status',
       'page_views_total', 'page_media_view', 'page_total_media_view_unique']
for k, (pid, l) in P.items():
    t = tok(l)
    print('==', k)
    for m in MET:
        d = http(f"{G}/{pid}/insights?" + urllib.parse.urlencode(dict(metric=m, period='day', since='2024-03-01', until='2024-03-08', access_token=t)))
        if 'error' in d: print(f"  {m:55} ERROR {d['error'].get('message','')[:60]}"); continue
        vals = [v['value'] for it in d.get('data', []) for v in it['values']]
        print(f"  {m:55} {str(vals[:4])[:90] if vals else 'vacío'}")
    for ruta, campos in [('videos', 'id,title,description,created_time,length,permalink_url'), ('published_posts', 'id,created_time,message,status_type,permalink_url'), ('live_videos', 'id,title,creation_time,status')]:
        d = http(f"{G}/{pid}/{ruta}?" + urllib.parse.urlencode(dict(fields=campos, limit=5, since='2024-02-01', until='2024-02-08', access_token=t)))
        if 'error' in d: print(f"  /{ruta} ERROR {d['error'].get('message','')[:80]}"); continue
        print(f"  /{ruta}: {len(d.get('data', []))}", [{a: str(b)[:50] for a, b in x.items()} for x in d.get('data', [])[:2]])
