#!/bin/bash
# Lädt Template und Schrift in die Higgsfield-Sandbox: bash setup.sh
set -e
mkdir -p ~/nightlet && cd ~/nightlet
B=https://raw.githubusercontent.com/Sophiadf1717/nightlet-ad-images/gh-pages/tools
curl -sfL -o nightlet_template.py $B/nightlet_template.py
[ -f Inter.ttf ] || curl -sfL -o Inter.ttf "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf"
echo "setup ok: $(pwd)"
