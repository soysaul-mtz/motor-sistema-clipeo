"""Descomprime los datos grandes (.json.gz → .json) para que los scripts los lean. Se puede correr las veces que sea.
uso: python3 descomprimir.py"""
import gzip, shutil
from pathlib import Path
for gz in sorted(Path(__file__).parent.rglob("*.json.gz")):
    sal = gz.with_suffix("")
    if sal.exists() and sal.stat().st_mtime >= gz.stat().st_mtime:
        continue
    with gzip.open(gz, "rb") as a, open(sal, "wb") as b:
        shutil.copyfileobj(a, b)
    print("listo", sal.relative_to(Path(__file__).parent), f"{sal.stat().st_size / 1e6:.0f} MB")
