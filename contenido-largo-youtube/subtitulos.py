#!/usr/bin/env python3
"""Baja los subtítulos automáticos en español de los videos largos públicos y los deja como texto con tiempos.

    python3 subtitulos.py            # todos los de 20 min o más, del más nuevo al más viejo
    python3 subtitulos.py 2400 200   # mínimo de segundos y tope de videos en esta corrida

Salida: datos/<canal>/transcripciones/<id>.txt con líneas «MMM:SS texto». Se puede cortar y retomar.
Usa yt-dlp (datos públicos, no gasta cuota de la API).
"""
import json, subprocess, sys, tempfile
from pathlib import Path
import bajar_canal as b

SAL = Path(b.BASE) / "transcripciones"
HILOS = 3                 # descargas a la vez; más de esto y YouTube empieza a frenar


def bajar(vid):
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(["yt-dlp", "--skip-download", "--write-auto-subs", "--sub-langs", "es-orig,es",
                            "--sub-format", "json3", "-o", f"{tmp}/%(id)s",
                            f"https://www.youtube.com/watch?v={vid}"], capture_output=True, text=True)
        arch = sorted(Path(tmp).glob("*.json3"), key=lambda p: "orig" not in p.name)
        if not arch:
            return None, (r.stderr or r.stdout)[-200:]
        ev = json.loads(arch[0].read_text()).get("events", [])
    lin = []
    for e in ev:
        t = "".join(s.get("utf8", "") for s in e.get("segs", []) or []).replace("\n", " ").strip()
        if t:
            lin.append((e.get("tStartMs", 0) / 1000, t))
    return lin, ""


def main():
    minimo = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 6
    SAL.mkdir(parents=True, exist_ok=True)
    videos = sorted((v for v in b.cargar("videos.json") if v["dur"] >= minimo and v["privacidad"] == "public"),
                    key=lambda v: v["fecha"], reverse=True)
    faltan = [v for v in videos if not (SAL / (v["id"] + ".txt")).exists()][:tope]
    print("Videos:", len(videos), "| faltan:", len(faltan), flush=True)
    from concurrent.futures import ThreadPoolExecutor
    fallas = []

    def una(v):
        lin, err = bajar(v["id"])
        if lin is None:
            return v["id"], err
        (SAL / (v["id"] + ".txt")).write_text(
            "\n".join(f"{int(a // 60):03d}:{int(a % 60):02d} {t}" for a, t in lin))
        return v["id"], ""

    with ThreadPoolExecutor(HILOS) as grupo:
        for n, (vid, err) in enumerate(grupo.map(una, faltan), 1):
            if err:
                fallas.append(vid)
                print("  sin subtítulos", vid, err.replace("\n", " ")[-120:], flush=True)
            if n % 25 == 0:
                print("  transcripciones:", n, "de", len(faltan), flush=True)
            if len(fallas) >= 25 and len(fallas) > n * 0.5:
                print("Más de la mitad falla: YouTube está frenando. Se retoma después.")
                grupo.shutdown(cancel_futures=True)
                break
    print("Hechas:", len(list(SAL.glob("*.txt"))))


if __name__ == "__main__":
    main()
