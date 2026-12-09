"""Split the source course (In_Context_B2_C1_Skills_Course.docx) into data/source/NN.json, one file per unit.

Usage: python3 scripts/extract.py <course.docx>
Each unit in the source has: warm-up questions, 12 vocabulary items with definitions, a sample answer,
4 speaking questions, an article with 3 questions, a grammar explanation with examples, 6 practice items and
a key, and a listening script with 5 questions and a key.
"""
import json
import re
import sys
from pathlib import Path

import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parent.parent
NUM = re.compile(r"^(\d)\.\s+(.*)$")


def blocks(path):
    d = docx.Document(path)
    for ch in d.element.body.iterchildren():
        tag = ch.tag.split("}")[1]
        if tag == "p":
            t = Paragraph(ch, d).text.strip()
            if t:
                yield "p", t
        elif tag == "tbl":
            rows = []
            for r in Table(ch, d).rows:
                cells = []
                for c in r.cells:
                    x = c.text.strip()
                    if not cells or cells[-1] != x:
                        cells.append(x)
                rows.append(cells)
            yield "t", rows


def main(path):
    items = list(blocks(path))
    starts = [i for i, (k, v) in enumerate(items) if k == "t" and v and v[0] and v[0][0].startswith("UNIT ")]
    starts.append(len(items))
    for a, b in zip(starts, starts[1:]):
        head = items[a][1][0][0].split("\n")
        n = int(head[0].split()[1])
        u = {"n": n, "topic": head[1].strip(), "title": head[2].strip(), "warmup": [], "vocab": [], "sample": "",
             "speaking": [], "article": [], "article_q": [], "grammar_text": [], "grammar_examples": [],
             "grammar_practice": [], "grammar_key": [], "listening_intro": "", "script": [], "listening_q": [],
             "listening_key": []}
        stage = "warmup"
        for kind, v in items[a + 1:b]:
            if kind == "t":
                first = v[0][0] if v and v[0] else ""
                if first.startswith("ANSWER KEY"):
                    lines = [x.strip() for x in first.split("\n")[1:] if x.strip()]
                    key = [re.sub(r"^\d\.\s+", "", x) for x in lines]
                    if stage in ("grammar", "gpractice"):
                        u["grammar_key"] = key
                        stage = "listening"
                    else:
                        u["listening_key"] = key
                continue
            t = v
            if t.startswith("Discuss these questions"):
                continue
            if t.startswith("●"):
                term, _, meaning = t.lstrip("● ").partition("—")
                u["vocab"].append({"term": term.strip(), "meaning": meaning.strip()})
                stage = "vocab"
                continue
            m = NUM.match(t)
            if stage == "warmup" and m:
                u["warmup"].append(m.group(2).strip())
            elif stage == "vocab" and not m:
                u["sample"] = t
                stage = "speaking"
            elif stage == "speaking" and m:
                u["speaking"].append(m.group(2).strip())
            elif stage in ("speaking", "article") and not m:
                u["article"].append(t)
                stage = "article"
            elif stage in ("article", "articleq") and m:
                u["article_q"].append(m.group(2).strip())
                stage = "articleq"
            elif stage in ("articleq", "grammar") and not m and not t.startswith("—"):
                u["grammar_text"].append(t)
                stage = "grammar"
            elif t.startswith("—"):
                u["grammar_examples"].append(t.lstrip("— ").strip())
                stage = "grammar"
            elif stage in ("grammar", "gpractice") and m:
                u["grammar_practice"].append(m.group(2).strip())
                stage = "gpractice"
            elif stage == "listening" and t.startswith("You will hear"):
                u["listening_intro"] = t
            elif stage == "listening" and re.match(r"^SPEAKER [AB]:", t):
                who, _, line = t.partition(":")
                u["script"].append([who.split()[1], line.strip()])
            elif stage == "listening" and m:
                u["listening_q"].append(m.group(2).strip())
        out = ROOT / "data" / "source" / f"{n:02d}.json"
        out.write_text(json.dumps(u, ensure_ascii=False, indent=1), encoding="utf-8")
        print(n, u["topic"], {k: len(x) for k, x in u.items() if isinstance(x, list)})


if __name__ == "__main__":
    main(sys.argv[1])
