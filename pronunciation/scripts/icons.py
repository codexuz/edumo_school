"""Collect the SVG icons used by the book into data/icons.json (so the build needs no icon packages).

Usage: python3 scripts/icons.py <node_modules/@iconify-json dir>
Open Iconify sets: Material Design Icons (Apache-2.0), Game-icons.net (CC BY 3.0), Healthicons (MIT), Hugeicons (MIT).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEED = ["mdi:headphones", "mdi:alert-circle", "mdi:account-voice", "mdi:lightbulb-on", "mdi:close-circle", "mdi:check-circle",
        "mdi:star-four-points", "mdi:microphone", "mdi:volume-high", "mdi:book-open-variant", "mdi:alphabetical-variant",
        "mdi:music-note", "mdi:sine-wave", "mdi:chat-processing", "mdi:ear-hearing", "mdi:pencil", "mdi:waveform",
        "mdi:format-letter-case", "mdi:speaker-wireless", "mdi:chart-bell-curve", "mdi:arrow-top-right-thick",
        "mdi:arrow-bottom-right-thick", "mdi:account-tie-voice", "mdi:comment-quote", "mdi:translate",
        "game-icons:lips", "game-icons:tongue", "game-icons:shouting", "game-icons:talk", "game-icons:sound-waves",
        "game-icons:speaker", "game-icons:drum", "game-icons:conversation", "game-icons:open-book",
        "healthicons:mouth", "healthicons:ear", "hugeicons:voice", "hugeicons:voice-id", "hugeicons:music-note-01"]


def main(src):
    sets, out = {}, {}
    for ident in NEED:
        prefix, name = ident.split(":")
        if prefix not in sets:
            sets[prefix] = json.loads((Path(src) / prefix / "icons.json").read_text(encoding="utf-8"))
        s = sets[prefix]
        name = s.get("aliases", {}).get(name, {}).get("parent", name)
        ic = s["icons"][name]
        out[ident] = {"w": ic.get("width", s.get("width", 24)), "h": ic.get("height", s.get("height", 24)), "body": ic["body"]}
    (ROOT / "data" / "icons.json").write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print("icons:", len(out))


if __name__ == "__main__":
    main(sys.argv[1])
