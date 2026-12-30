# Word Time! 3: kids' vocabulary book (Teen2Teen 3)

A5 vocabulary workbook. It has 12 units, one per Teen2Teen 3 unit, and 174 words with Uzbek translations. Each unit is 4 pages long and has 9 steps:
Word Bank, Match, Spell It, Odd One Out, Fill the Gaps, Word Power (the unit's grammar), Say It! (social language), Word Search, and About Me + "Now I can".
An answer key and an A–Z word list are at the end.

The unit topics, grammar points and word lists follow the Teen2Teen 3 syllabus (`src/teen2teen3-syllabus.txt`). All exercises are original.

Build:
1. Only when the icons change: `python3 scripts/icons.py <node_modules/@iconify-json>`. It needs the npm packages @iconify-json/mdi and @iconify-json/game-icons.
2. `python3 scripts/build.py`
3. `node scripts/render.js`, which writes `dist/Word_Time_3.pdf`.
