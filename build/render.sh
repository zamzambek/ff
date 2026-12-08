#!/bin/bash
# Сборка PPTX → PDF → PNG 1920×1080
set -e
SK=${SK:?set SK to pptx skill dir}
cd "$(dirname "$0")"
APPLY_THEME=$SK/scripts/apply_theme.js node build.js
cd ..
F="Травмы_органов_брюшной_полости"
python $SK/scripts/office/validate.py "$F.pptx"
python $SK/scripts/office/soffice.py --headless --convert-to pdf --outdir . "$F.pptx" >/dev/null 2>&1
rm -rf png && mkdir png
pdftoppm -png -scale-to-x 1920 -scale-to-y 1080 "$F.pdf" png/slide
