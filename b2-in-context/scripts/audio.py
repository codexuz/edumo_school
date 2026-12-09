"""Generate the listening tracks with ElevenLabs -> audio/Unit_NN.mp3.

Usage: python3 scripts/audio.py [unit numbers]
Each track: the narrator reads the unit number and the task introduction, then the dialogue is read by two
voices with short pauses. Every line is cached in a scratch folder, so re-running only pays for new lines.
The API key is added by the network proxy (or taken from ELEVENLABS_API_KEY).
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path(os.environ.get("TTS_CACHE", Path(tempfile.gettempdir()) / "b2_tts_cache"))
MODEL = "eleven_multilingual_v2"
VOICE = {"narrator": "Xb7hH8MSUJpSbSDYk0k2",                         # Alice (British)
         "female": "pFZP5JQG7iQjIQuC4Bku",                           # Lily (British)
         "male_odd": "JBFqnCBsd6RMkjVDRZzb", "male_even": "onwK4e9ZLuTAKqWW03F9"}   # George / Daniel (British)
# gender of Speaker A and Speaker B in each unit
CAST = {1: "MF", 2: "FM", 3: "FM", 4: "FM", 5: "MF", 6: "MF", 7: "FM", 8: "FM", 9: "FM", 10: "MF", 11: "FM", 12: "FM"}
WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]


def tts(text, voice):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (hashlib.sha1(f"{voice}|{MODEL}|{text}".encode()).hexdigest() + ".mp3")
    if f.exists() and f.stat().st_size > 1000:
        return f
    body = json.dumps({"text": text, "model_id": MODEL,
                       "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.15}}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128",
                                 data=body, headers={"Content-Type": "application/json", "Accept": "audio/mpeg",
                                                     "xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")})
    with urllib.request.urlopen(req, timeout=180) as r:
        f.write_bytes(r.read())
    return f


def silence(sec, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(sec),
                    "-c:a", "libmp3lame", "-b:a", "128k", str(out)], check=True)
    return out


def track(n):
    u = json.loads((ROOT / "data" / "source" / f"{n:02d}.json").read_text(encoding="utf-8"))
    male = VOICE["male_odd"] if n % 2 else VOICE["male_even"]
    cast = {"A": male if CAST[n][0] == "M" else VOICE["female"], "B": male if CAST[n][1] == "M" else VOICE["female"]}
    with tempfile.TemporaryDirectory() as tmp:
        gap, pause = silence(0.45, Path(tmp) / "gap.mp3"), silence(1.2, Path(tmp) / "pause.mp3")
        parts = [tts(f"Unit {WORDS[n - 1]}. Listening. {u['listening_intro']}", VOICE["narrator"]), pause]
        for who, line in u["script"]:
            parts += [tts(line, cast[who]), gap]
        lst = Path(tmp) / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts))
        out = ROOT / "audio" / f"Unit_{n:02d}.mp3"
        out.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-ac", "1", "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "96k", str(out)], check=True)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
                         capture_output=True, text=True).stdout.strip()
    print(f"Unit {n}: {out.name} {float(dur):.0f}s", flush=True)


if __name__ == "__main__":
    for n in [int(x) for x in sys.argv[1:]] or range(1, 13):
        track(n)
