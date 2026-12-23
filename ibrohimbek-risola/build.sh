#!/usr/bin/env bash
# Build the Ibrohimbek qo'rboshi risola: content -> HTML -> paginated A4 PDF (cover and back cover included).
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/build.py
node scripts/render.js
python3 - <<'PY'
from pypdf import PdfReader, PdfWriter
w = PdfWriter()
for p in PdfReader("dist/risola_interior.pdf").pages:
    w.add_page(p)
w.add_metadata({"/Title": "Ibrohimbek qo‘rboshi (1889–1932): hayoti, kurashi va tarixiy taqdiri", "/Author": "Impulse o‘quv markazi"})
w.compress_identical_objects()
with open("dist/Ibrohimbek_qorboshi_ilmiy_risola.pdf", "wb") as f:
    w.write(f)
PY
rm -f dist/risola_interior.pdf dist/mock.html
echo "dist/Ibrohimbek_qorboshi_ilmiy_risola.pdf"
