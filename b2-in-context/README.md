# In Context · B2

A B2 English skills course book in 12 topic units, based on the *In Context* course (`In_Context_B2_C1_Skills_Course.docx`). It keeps the course's topics, vocabulary, articles, first grammar point and dialogues. On top of that it adds a second grammar point to every unit, many more exercises and a recorded listening for every unit.

Each unit takes five A4 pages with two columns, and every unit has the same seven sections:

1. **Warm-up:** five discussion questions.
2. **Vocabulary:** 12 words and phrases, each with a meaning, an Uzbek translation and two example sentences. A sample answer uses all of the words, and four "Your turn" speaking questions follow it.
3. **Vocabulary practice:**
   - A: match the words with their meanings;
   - B: complete sentences from a word box;
   - C: word formation;
   - D: collocations (multiple choice).
4. **Reading:** the unit article, with the unit's vocabulary highlighted.
   - A: multiple choice;
   - B: open questions.
5. **Grammar 1:** the course's grammar point, with an explanation and examples.
   - A: practice sentences;
   - B: multiple choice;
   - C: spot the error;
   - D: sentence building.
6. **Grammar 2:** a new grammar point, with an explanation and a summary table.
   - A: multiple choice;
   - B: spot the error;
   - C: sentence building;
   - D: key word transformation.
7. **Listening:** a recorded dialogue (`audio/Unit_NN.mp3`).
   - A: comprehension questions;
   - B: listen and complete, with sentences from the script with the unit vocabulary gapped.

At the back of the book are a full answer key and all 12 audioscripts. The contents page lists both grammar points for each unit.

| Unit | Topic | Grammar 1 | Grammar 2 |
|---|---|---|---|
| 1 | Lifestyle | used to / be used to / get used to | present simple and continuous |
| 2 | High Energy | gerunds and infinitives | phrasal verbs |
| 3 | A Change for the Better? | comparatives and superlatives | modifying comparatives; the …er, the …er |
| 4 | A Good Story | so and such | narrative tenses |
| 5 | Doing What You Have To | obligation and permission | obligation in the past; needn't have |
| 6 | Relative Relationships | relative clauses | participle clauses |
| 7 | Value for Money | present perfect simple and continuous | causative have / get |
| 8 | On the Move | future forms | future continuous and future perfect |
| 9 | Mystery and Imagination | modals of deduction | wish and if only |
| 10 | Nothing But the Truth | reported speech | reporting verbs |
| 11 | What on Earth's Going On? | the passive | impersonal passive |
| 12 | Looking After Yourself | quantifiers | conditionals |

## Audio
`audio/Unit_01.mp3` to `audio/Unit_12.mp3` were generated with ElevenLabs (model `eleven_multilingual_v2`). Each track starts with a short narrator introduction (Alice), followed by the dialogue. Lily voices the female speaker. George voices the male speaker in odd-numbered units and Daniel in even-numbered units.

To regenerate the tracks, run `python3 scripts/audio.py [unit …]`. It needs network access to `api.elevenlabs.io` with an API key; the key is never stored in this repository. It also needs `ffmpeg`.

## Files
- `data/source/NN.json`: the course content, extracted from the docx by `scripts/extract.py <docx>`.
- `data/units/NN.json`: the new content for each unit: Uzbek meanings and examples, the vocabulary, reading and grammar exercises, and the Grammar 2 explanation, table and tasks.
- `scripts/build.py` → `dist/mock.html`. `scripts/render.js` paginates it into two columns → `dist/mock_interior.pdf`.
- `scripts/cover.py` and `scripts/cover_render.js` make the Impulse cover, in violet. `scripts/merge.py` assembles the final PDF.

## Build
Run `./build.sh`. It writes `dist/In_Context_B2.pdf` (cover, 72 interior pages, back cover) and `dist/In_Context_B2_Cover_spread_A4.pdf`. It needs Python with qrcode, pypdf and Pillow, Playwright with Chromium, and poppler-utils.
