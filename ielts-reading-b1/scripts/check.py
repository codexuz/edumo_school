"""Check every data/units/NN.json against SCHEMA.md. Usage: python3 scripts/check.py"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVEL = {"a2": dict(vocab=12, paras=5, words=(280, 360), limit=1), "b1": dict(vocab=15, paras=6, words=(440, 530), limit=2)}
CFG = LEVEL["b1" if ROOT.name.endswith("b1") else "a2"]


def in_text(a, text):
    return re.search(r"(?<![\w-])" + re.escape(a.lower()) + r"(?![\w-])", text.lower()) is not None


def main():
    seen, bad = Counter(), 0
    for f in sorted((ROOT / "data" / "units").glob("*.json")):
        u = json.loads(f.read_text(encoding="utf-8"))
        P = " ".join(u["passage"])
        wc, err = len(P.split()), []
        counts = (len(u["vocab"]), len(u["passage"]), len(u["tfng"]), len(u["mcq"]), len(u["which_para"]), len(u["completion"]),
                  len(u["vocab_match"]), len(u["gapfill"]))
        if counts != (CFG["vocab"], CFG["paras"], 5, 3, 2, 3, 6, 6):
            err.append(f"counts {counts}")
        lo, hi = CFG["words"]
        if not lo <= wc <= hi:
            err.append(f"{wc} words")
        vw = [v["word"] for v in u["vocab"]]
        for v in u["vocab"]:
            w = v["word"].lower()
            if w[:max(4, len(w) - 2)] not in P.lower():
                err.append(f"vocab not in passage: {v['word']}")
            if not v.get("uz") or not v.get("ex") or not v.get("pos"):
                err.append(f"vocab fields: {v['word']}")
        if {q["a"] for q in u["tfng"]} != {"TRUE", "FALSE", "NOT GIVEN"}:
            err.append("tfng labels")
        for q in u["mcq"]:
            if len(q["options"]) != 3 or q["a"] not in "ABC":
                err.append(f"mcq {q['q'][:25]}")
        letters = "ABCDEF"[:CFG["paras"]]
        if any(q["a"] not in letters for q in u["which_para"]):
            err.append("which_para letter")
        for q in u["completion"]:
            alts = [x.strip() for x in q["a"].split("/")]
            if q["q"].count("______") != 1:
                err.append(f"completion gap: {q['q'][:25]}")
            if not any(in_text(x, P) for x in alts):
                err.append(f"completion not in passage: {q['a']}")
            if any(len(x.split()) > CFG["limit"] for x in alts):
                err.append(f"completion too long: {q['a']}")
        for m in u["vocab_match"]:
            if m["word"] not in vw:
                err.append(f"match word {m['word']}")
        for g in u["gapfill"]:
            if g["a"] not in vw or g["s"].count("______") != 1:
                err.append(f"gapfill {g['a']}")
        if u["n"] > 12:                               # units 13+ must not repeat earlier vocabulary
            rep = [w for w in vw if seen[w.lower()]]
            if rep:
                err.append(f"repeated vocab: {rep}")
        for w in vw:
            seen[w.lower()] += 1
        bad += bool(err)
        print(f"{f.name} {u['topic']:<20} {wc} words  {err or 'OK'}")
    print("units:", len(list((ROOT / 'data' / 'units').glob('*.json'))), "| different words:", len(seen))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
