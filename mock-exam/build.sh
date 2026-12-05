#!/usr/bin/env bash
# Build the Multilevel Mock Exam: papers (Listening, Reading, Writing) + answer sheets + teacher key.
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/build.py
node scripts/render.js
python3 scripts/merge.py
rm -f dist/*.html dist/paper.css dist/[0-9]_*.pdf dist/answer_key.pdf
