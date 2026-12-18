#!/bin/bash
# Deja el motor listo en esta computadora. Se puede volver a correr sin dañar nada.
# uso: ./instalar.sh
set -e
cd "$(dirname "$0")"
echo "== 1. Datos"
python3 descomprimir.py

echo "== 2. Programas"
if [ "$(uname)" = "Darwin" ]; then
  if ! command -v brew >/dev/null; then
    echo "Falta Homebrew. Instálalo desde https://brew.sh y vuelve a correr ./instalar.sh"; exit 1
  fi
  for p in ffmpeg yt-dlp; do command -v $p >/dev/null || brew install $p; done
else
  echo "No es Mac: instala ffmpeg y yt-dlp por tu cuenta. El clipper completo (contenido-corto-facebook/clipper/) solo corre en Mac; en Windows usa contenido-corto-facebook/estilo-reel/."
fi

echo "== 3. Python"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install --quiet --upgrade pip
.venv/bin/pip install --quiet -r requirements.txt

echo "== 4. Detector de personas (solo Mac)"
if [ "$(uname)" = "Darwin" ]; then
  if ! xcode-select -p >/dev/null 2>&1; then
    echo "Faltan las herramientas de Apple. Corre: xcode-select --install  y después otra vez ./instalar.sh"; exit 1
  fi
  C=contenido-corto-facebook/clipper/bin
  [ -x $C/personas ] || swiftc -O $C/personas.swift -o $C/personas
fi

echo "== 5. Comprobación"
.venv/bin/python verificar.py
