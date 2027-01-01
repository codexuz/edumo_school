"""Generate the book's audio with Kokoro TTS (kokoro-onnx, British voices).

usage: python3 scripts/audio.py <model.onnx> <voices.bin> [unit numbers…]
Writes audio/Track_00.mp3 (IPA chart words) and audio/Unit_NN.mp3.
"""
import json
import pathlib
import re
import subprocess
import sys

import numpy as np
from kokoro_onnx import Kokoro

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "audio"
SR = 24000
NARRATOR, VOICE_A, VOICE_B = "bf_emma", "bf_emma", "bm_george"
NUM = "one two three four five six seven eight nine ten eleven twelve".split()

tts = Kokoro(sys.argv[1], sys.argv[2])


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\((?:w|j|r|t|d)\)", lambda m: m.group(0)[1] if m.group(0) in ("(t)", "(d)") else "", s)
    s = s.replace("↘↗", "...").replace("‿", " ").replace(" / ", ", ").replace("/", ", ")
    s = re.sub(r"[*\[\]{}·↗↘→●○]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# noun/verb stress pairs: phonemes forced from the book's stress marks ({re}cord = noun, re{cord} = verb)
PAIRS = {"record": ("ɹˈɛkɔːd", "ɹɪkˈɔːd"), "present": ("pɹˈɛzənt", "pɹɪzˈɛnt"), "object": ("ˈɒbdʒɛkt", "əbdʒˈɛkt"),
         "import": ("ˈɪmpɔːt", "ɪmpˈɔːt"), "export": ("ˈɛkspɔːt", "ɛkspˈɔːt"), "progress": ("pɹˈəʊɡɹɛs", "pɹəɡɹˈɛs"),
         "increase": ("ˈɪŋkɹiːs", "ɪŋkɹˈiːs"), "desert": ("dˈɛzət", "dɪzˈɜːt"), "permit": ("pˈɜːmɪt", "pəmˈɪt"),
         "conflict": ("kˈɒnflɪkt", "kənflˈɪkt")}


def forced_phonemes(raw, text):
    marks = []
    for m in re.finditer(r"[A-Za-z{}]+", raw):
        w = m.group(0)
        base = w.replace("{", "").replace("}", "").lower()
        if base in PAIRS:
            if "{" in w:
                marks.append((base, 0 if w.startswith("{") else 1))
            elif w != base and w != base.capitalize():          # REcord / reCORD
                marks.append((base, 0 if w[:2].isupper() else 1))
    if not marks:
        return None
    ph = tts.tokenizer.phonemize(text, "en-gb")
    pos = 0
    for base, k in marks:
        best = None
        for cand in PAIRS[base]:
            i = ph.find(cand, pos)
            if i >= 0 and (best is None or i < best[0]):
                best = (i, cand)
        if best:
            i, cand = best
            ph = ph[:i] + PAIRS[base][k] + ph[i + len(cand):]
            pos = i + len(PAIRS[base][k])
    return ph


def say(text, voice=VOICE_A, speed=0.9):
    raw, text = text, clean(text)
    if not text:
        return np.zeros(0, np.float32)
    ph = forced_phonemes(raw, text)
    if ph:
        a, _ = tts.create(ph, voice=voice, speed=speed, lang="en-gb", is_phonemes=True)
    else:
        a, _ = tts.create(text, voice=voice, speed=speed, lang="en-gb")
    return a.astype(np.float32)


def gap(sec):
    return np.zeros(int(SR * sec), np.float32)


def repeat_pause(text):
    return gap(1.0 + 0.055 * len(clean(text)))


class Track:
    def __init__(self):
        self.parts = []

    def add(self, *xs):
        self.parts.extend(xs)

    def line(self, text, voice=NARRATOR, after=0.6, speed=0.9):
        self.add(say(text, voice, speed), gap(after))

    def save(self, name):
        a = np.concatenate(self.parts)
        a = a / max(1e-6, np.abs(a).max()) * 0.9
        pcm = (a * 32767).astype("<i2").tobytes()
        OUT.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-codec:a", "libmp3lame", "-b:a", "64k", str(OUT / name)], input=pcm, check=True)
        return len(a) / SR


def chip_text(ex):
    w = ex[0]
    if re.fullmatch(r"[\s●○·/0-9A-Z-]*", clean(w) or "●"):
        return ""
    return w.split(" / ")[0].replace(" → ", ", ")


def tick_text(x, i, a, b, k):
    if x.get("texts"):
        return x["texts"][i]
    w = (a, b)[k]
    if re.fullmatch(r"[A-Z]{2,}[a-z]+|[a-z]+[A-Z]{2,}", w):
        # stress pairs: REcord (noun) / reCORD (verb)
        m = re.match(r"([A-Z]+)([a-z]+)$", w) or re.match(r"([a-z]+)([A-Z]+)$", w)
        marked = "{" + m.group(1).lower() + "}" + m.group(2) if w[0].isupper() else m.group(1) + "{" + m.group(2).lower() + "}"
        return ("a " if w[0].isupper() else "to ") + marked
    return w.replace("£", "") + (" pounds" if "£" in w else "")


def exercise_audio(t, x, k):
    t.line(f"Exercise {k}.", after=0.8)
    typ, it = x["type"], x.get("items", [])
    if typ == "tick":
        for i, (a, b, c) in enumerate(it):
            t.line(NUM[i] + ".", after=0.3)
            t.line(tick_text(x, i, a, b, c), VOICE_A, after=1.8)
    elif typ == "stress":
        for i, (w, _) in enumerate(it):
            t.line(NUM[i] + ".", after=0.3)
            t.line(w.replace("·", ""), VOICE_A, after=1.6)
    elif typ in ("mark", "arrow", "gap"):
        for i, q in enumerate(it):
            s = q if isinstance(q, str) else q[0]
            s = s.split(" → ")[0].split(" B: ")[-1] if typ != "mark" else s
            if typ == "arrow":
                ans = q[1]
                s = clean(s).rstrip(".?!") + {"↗": "?", "↘": ".", "↘↗": "..."}.get(ans, ".")
            t.line(NUM[i] + ".", after=0.3)
            t.line(s, VOICE_A, after=1.8)
    elif typ == "read":
        text = x["text"]
        if x.get("title"):
            t.line(x["title"], after=0.8)
        if isinstance(text, list) and x.get("genre") == "dialogue":
            voices, who = {}, [VOICE_A, VOICE_B]
            for l in text:
                name, s = l.split(":", 1)
                v = voices.setdefault(name, who[len(voices) % 2])
                t.line(s, v, after=0.5)
        else:
            for par in (text if isinstance(text, list) else text.split("\n")):
                t.line(par, VOICE_A, after=0.7)
    t.add(gap(1.2))


def unit_track(u):
    t = Track()
    t.line(f"Say It Right. Unit {u['n']}. {u['title']}.", after=1.2)
    t.line("Listen and repeat.", after=0.8)
    for r in u["rules"]:
        for ex in r.get("ex", []):
            w = chip_text(ex)
            if w:
                t.add(say(w), repeat_pause(w))
    t.line("Listen and read.", after=0.8)
    for i, s in enumerate(u["say"]):
        t.add(say(s), repeat_pause(s))
    t.line("Tongue twister.", after=0.6)
    t.add(say(u["twister"], speed=0.85), gap(1.5), say(u["twister"], speed=1.05), gap(1.5))
    k = 0
    for x in u["ex"]:
        k += 1
        if x["type"] == "tick" or x.get("audio"):
            exercise_audio(t, x, k)
    return t.save(f"Unit_{u['n']:02d}.mp3")


def ipa_track():
    extra = json.loads((ROOT / "data/extra.json").read_text())
    t = Track()
    t.line("Say It Right. Track zero. The sounds of English. Listen and repeat.", after=1.2)
    for title, key in (("Vowels.", "vowels"), ("Diphthongs.", "diphthongs"), ("Consonants.", "consonants")):
        t.line(title, after=0.8)
        for row in extra[key]:
            w = clean(row[1])
            t.add(say(w), gap(0.9), say(w), gap(1.3))
    return t.save("Track_00.mp3")


if __name__ == "__main__":
    want = {int(a) for a in sys.argv[3:]}
    units = [json.loads(p.read_text()) for p in sorted((ROOT / "data/units").glob("*.json"))]
    if not want or 0 in want:
        print("Track_00", round(ipa_track()), "s", flush=True)
    for u in units:
        if not want or u["n"] in want:
            print(f"Unit_{u['n']:02d}", round(unit_track(u)), "s", flush=True)
