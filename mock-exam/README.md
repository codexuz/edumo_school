# Multilevel Mock Exam — Listening · Reading · Writing

One printable mock exam in the official Multilevel paper layout (plain one-column papers, "Page N" footers,
cover page with parts, rules, name and signature), followed by the official-style answer sheets.

| File (dist/) | What it is |
|---|---|
| `Multilevel_Mock_Exam.pdf` | Paper 1 Listening (6 pp) · Paper 2 Reading (9 pp) · Paper 3 Writing (3 pp) · Answer sheet (L+R) · Writing answer sheet (3 pp) |
| `Answer_Sheets.pdf` | Only the answer sheets, for extra copies |
| `Answer_Key.pdf` | Teacher key (do not hand out) |

## Sources
- **Listening** — `../mock-book/data/listening-10.json` (official answers: `../mock-book/data/keys/official.json`, mock 10).
  Play the Mock Test 10 audio. The map shows places A–I, so Part 4 says "(A-I) … FOUR extra options" and the sheet has A–I bubbles.
- **Reading** — `data/reading.json`: Part 1 "Olivia" (gap text), Parts 2–4 from *Part234.pdf* (holiday adverts, Tiny Countries,
  Africa – Environmental Recovery), Part 5 from *Exam Reading Part-5.pdf* (Remote and Hybrid Work). Key solved and stored in the file.
  Watermark "2025" removed; spelling slips fixed (Afrcia, Askelash, Tsonge, spinachs…).
- **Writing** — AquaZone pool closure (Task 1.1 informal ~50 words, Task 1.2 formal 120–150 words) and
  Task 2 "Are exams the best way to test students' knowledge?" (180–200 words), in `scripts/build.py`.

## Build
```
./build.sh
```
`scripts/build.py` → HTML, `scripts/render.js` → PDFs (Playwright/Chromium), `scripts/merge.py` → merged PDFs (checks page counts).
