import os, json, subprocess, urllib.request, urllib.parse, collections
G = 'https://graph.facebook.com/v25.0'
P = {'sin': ('112343994446588', 'meta-page-token-sinergeticos-ws'), 'js': ('116448309978756', 'meta-page-token-jorgeserratos')}
def tok(l): return subprocess.run(['security', 'find-generic-password', '-a', os.environ['USER'], '-s', l, '-w'], capture_output=True, text=True).stdout.strip()
def http(url):
    try: return json.load(urllib.request.urlopen(url, timeout=60))
    except urllib.error.HTTPError as e: return json.load(e)
    except Exception as e: return {'error': {'message': str(e)}}
MET = 'blue_reels_play_count,fb_reels_total_plays,post_video_avg_time_watched,post_video_view_time,post_video_retention_graph,post_video_followers,post_video_social_actions'
MET2 = 'total_video_views,total_video_views_unique,total_video_avg_time_watched,total_video_view_total_time,total_video_complete_views,total_video_10s_views,total_video_30s_views,total_video_impressions,total_video_retention_graph,total_video_ad_break_earnings,total_video_reactions_by_type_total'
pid, l = P['js']; t = tok(l)
d = http(f"{G}/{pid}/videos?" + urllib.parse.urlencode(dict(fields='id,description,created_time,length,permalink_url', limit=100, since='2024-02-01', until='2024-02-08', access_token=t)))
vs = d.get('data', [])
print('videos JS 1-8 feb:', len(vs), collections.Counter(v['permalink_url'].split('/')[1] for v in vs))
for v in vs[:3]:
    print(v['id'], v['created_time'], v['length'], v['permalink_url'], v.get('description', '')[:50])
    for nombre, m in [('reel', MET), ('video', MET2), ('todas', '')]:
        r = http(f"{G}/{v['id']}/video_insights?" + urllib.parse.urlencode(dict(access_token=t) | ({'metric': m} if m else {})))
        if 'error' in r: print('  ', nombre, 'ERROR', r['error'].get('message', '')[:90]); continue
        print('  ', nombre, {x['name']: str(x['values'][0]['value'])[:40] for x in r.get('data', [])})
# posts: tipos y reacciones
for k in P:
    pid, l = P[k]; t = tok(l)
    d = http(f"{G}/{pid}/published_posts?" + urllib.parse.urlencode(dict(fields='id,created_time,status_type,shares,reactions.summary(total_count).limit(0),comments.summary(total_count).limit(0),attachments{media_type,type}', limit=100, since='2024-02-01', until='2024-02-04', access_token=t)))
    if 'error' in d: print(k, 'posts ERROR', d['error'].get('message', '')[:120]); continue
    ps = d.get('data', [])
    print(k, 'posts 1-4 feb:', len(ps), collections.Counter((p.get('status_type'), (p.get('attachments', {}).get('data') or [{}])[0].get('media_type')) for p in ps))
    print('   ejemplo', {a: str(b)[:70] for a, b in ps[0].items()} if ps else None)
