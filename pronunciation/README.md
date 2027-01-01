# Say It Right! · Ingliz tili talaffuzi

An English pronunciation book for Uzbek speakers (A1–B2). It has 24 units in three parts, with explanations in Uzbek and audio for every unit.

| Part | Units | Topic |
|---|---|---|
| A · O‘qish qoidalari va tovushlar | 1–13 | letters and sounds, short and long vowels, magic E, vowel teams, vowels with R, diphthongs, the schwa, consonant pairs (th, sh, ch, ng…), C/G/S/X, silent letters, sounds that are hard for Uzbek speakers, -s/-ed endings, suffixes and consonant clusters |
| B · Urg‘u | 14–19 | syllables and word stress, noun/verb pairs (REcord / reCORD), suffixes and stress, compounds, numbers and phrasal verbs, sentence stress and weak forms, connected speech |
| C · Intonatsiya | 20–24 | falling ↘ and rising ↗ intonation, lists, choice questions and question tags, contrastive stress and fall-rise ↘↗, thought groups and feelings |

Each unit takes two A4 pages.

1. **Rules page:**
   - rule cards with IPA, example chips, mouth-position hints, stress dots (●○○) and pitch curves;
   - an “O‘zbeklar uchun diqqat!” box about the typical mistakes of Uzbek speakers;
   - “Tinglang va o‘qing” sentences and a tongue twister.
2. **Exercise page:** four or five exercises. The types are:
   - sort, odd one out, multiple choice;
   - mark the stress, gap fill;
   - listen and tick (minimal pairs);
   - underline, match, mark the intonation ↗/↘;
   - linking ‿ and thought groups /;
   - a maze;
   - a short read-aloud text set as a real document (message, ad, postcard, recipe, limerick, diary, news, dialogue, interview, speech).

At the back of the book are an IPA chart of the 44 sounds, a list of 60 words that are often mispronounced, and the answer key.

The exercise formats were inspired by pronunciation course books. All texts, passages and exercises were written for this book.

## Files

- `data/units/NN-*.json`: unit content (rules, warning, sentences, twister, exercises).
- `data/extra.json`: IPA chart and the word list.
- `data/icons.json`: SVG icons (Iconify open-licence sets), made by `scripts/icons.py`.
- `scripts/build.py`: builds `dist/say-it-right.html`.
- `scripts/style.css`: book design.
- `scripts/render.js`: makes `dist/Say_It_Right.pdf` with Playwright, fills in the contents page numbers, and reports any page whose content overflows.
- `scripts/audio.py`: makes the audio with Kokoro TTS (British voices `bf_emma` and `bm_george`, `en-gb`).
- `audio/Track_00.mp3`: example words for the IPA chart.
- `audio/Unit_NN.mp3`, one per unit:
  - rule examples and sentences, each followed by a pause to repeat;
  - the tongue twister;
  - the listening exercises;
  - read-aloud texts, with dialogues in two voices.

## Build

```bash
python3 scripts/build.py && node scripts/render.js
```

```bash
pip install kokoro-onnx
python3 scripts/audio.py kokoro-v1.0.onnx voices-v1.0.bin        # all tracks
python3 scripts/audio.py kokoro-v1.0.onnx voices-v1.0.bin 7 15   # only units 7 and 15
```

The Kokoro model files (`kokoro-v1.0.onnx` and `voices-v1.0.bin`) are not in the repository. Download them from the kokoro-onnx releases.

## Notes on the audio

- For noun/verb pairs, `audio.py` forces the phonemes from the book's stress marks (`{re}cord` is the noun and `re{cord}` is the verb), so the stress is always correct.
- TTS cannot fully control intonation. The arrow exercises use the punctuation `?`, `.` and `...` to push the voice up or down. It is still best if a teacher models the intonation exercises in Part C (tag questions, fall-rise, bored/interested voice).
