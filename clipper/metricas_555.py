"""Baja métricas, retención y comentarios de la tanda publicada (por título) y de los demás videos de la página en esos días.
uso: python metricas_555.py   → 555/metricas/tanda_<fecha-hora>.json (una foto por corrida, para ver cómo crecen)"""
import json, subprocess, requests, time, pathlib, sys
PT = subprocess.run(["security","find-generic-password","-s","meta-page-token-sinergeticos-ws","-w"],capture_output=True,text=True).stdout.strip()
G = "https://graph.facebook.com/v25.0/"; PAG = "112343994446588"
def g(ruta, **p):
    for i in range(3):
        try: return requests.get(G+ruta, params={**p,"access_token":PT}, timeout=40).json()
        except Exception as e: err = str(e)[:80]; time.sleep(2)
    return {"error":{"message":err}}
def todos(ruta, tope=400, **p):
    out = []; r = g(ruta, **p)
    while True:
        out += r.get("data", []); sig = r.get("paging", {}).get("next")
        if not sig or len(out) >= tope: return out
        r = requests.get(sig, timeout=40).json()
DESDE = sys.argv[1] if len(sys.argv) > 1 else "2026-12-02"
tanda = json.loads(pathlib.Path("555/tanda1.json").read_text())
def clave(t): return "".join(c for c in t.lower() if c.isalnum())[:28]
porTitulo = {clave(v["titulo"]): c for c, v in tanda.items()}
vids = todos(f"{PAG}/videos", fields="created_time,description,length,views,permalink_url,post_id", limit=50, since=DESDE)
posts = {p["id"].split("_")[-1]: p for p in todos(f"{PAG}/published_posts", fields="created_time,shares,reactions.summary(total_count).limit(0),comments.summary(total_count).limit(0)", limit=50, since=DESDE)}
foto = {"hora": time.strftime("%Y-%m-%d %H:%M:%S"), "videos": []}
for v in vids:
    cod = porTitulo.get(clave(v.get("description") or ""))
    ins = {d["name"]: d["values"][0]["value"] for d in g(v["id"]+"/video_insights").get("data", [])}
    p = posts.get(v.get("post_id") or "", {})
    fila = {"id": v["id"], "cod": cod, "titulo": (v.get("description") or "").split("\n")[0], "dur": v.get("length"), "subido": v["created_time"], "publicado": p.get("created_time"),
            "vistas": v.get("views"), "plays": ins.get("fb_reels_total_plays"), "repeticiones": ins.get("fb_reels_replay_count"), "seg_prom": (ins.get("post_video_avg_time_watched") or 0)/1000,
            "min_vistos": (ins.get("post_video_view_time") or 0)/60000, "seguidores": ins.get("post_video_followers"), "retencion": ins.get("post_video_retention_graph"),
            "reacciones_tipo": ins.get("post_video_likes_by_reaction_type"), "social": ins.get("post_video_social_actions"),
            "reacciones": (p.get("reactions") or {}).get("summary", {}).get("total_count"), "comentarios_n": (p.get("comments") or {}).get("summary", {}).get("total_count"), "compartidos": (p.get("shares") or {}).get("count")}
    if cod:
        fila["comentarios"] = [{"t": c.get("message"), "likes": c.get("like_count"), "resp": c.get("comment_count")} for c in todos(f"{v['id']}/comments", tope=300, fields="message,like_count,comment_count,created_time", limit=100, order="reverse_chronological", filter="stream")]
    foto["videos"].append(fila)
    print(cod or "  --  ", v.get("views"), fila["titulo"][:50], "| otras métricas:", sorted(set(ins) - {"fb_reels_total_plays","fb_reels_replay_count","post_video_avg_time_watched","post_video_view_time","post_video_followers","post_video_retention_graph","post_video_likes_by_reaction_type","post_video_social_actions"}) if cod == "CLIP 2" else "", flush=True)
sal = pathlib.Path("555/metricas") / ("tanda_" + time.strftime("%Y%m%d_%H%M") + ".json"); sal.write_text(json.dumps(foto, ensure_ascii=False, indent=1)); print("guardado", sal)
