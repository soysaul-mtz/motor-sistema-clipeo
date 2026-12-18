#!/bin/sh
# Render final de la tanda 562: versiones largas, reels corregidos y nivelado. Uno tras otro.
cd "$HOME/Proyectos/motor-sistema-clipeo/contenido-corto-facebook/clipper" || exit 1
PY="$HOME/Proyectos/motor-sistema-clipeo/.venv/bin/python"
D="/Volumes/SANDISK K/Podcast /jokoi kenji"
"$PY" tanda_562_largos.py "LARGO 1" "LARGO 2" "LARGO 3" "LARGO 4" "LARGO 5" "LARGO 6" "LARGO 7" "LARGO 8" > 562/final.log 2>&1
"$PY" tanda_562.py "REEL 1" "REEL 2" "REEL 3" "REEL 4" "REEL 5" >> 562/final.log 2>&1
"$PY" nivelar.py "$D/Versiones largas" >> 562/final.log 2>&1
"$PY" nivelar.py "$D" >> 562/final.log 2>&1
echo TERMINADO >> 562/final.log
