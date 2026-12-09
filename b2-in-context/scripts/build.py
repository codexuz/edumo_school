"""Build the B2 coursebook "In Context" -> dist/mock.html (render.js paginates it into two-column A4 pages).

Data:
  data/source/NN.json  the unit as written in the original course (scripts/extract.py): warm-up, vocabulary,
                       sample answer, speaking questions, article, grammar, listening script and questions
  data/units/NN.json   what this edition adds: Uzbek meanings and two examples per word, four vocabulary
                       exercises, reading multiple choice, three more exercises for grammar 1, a second grammar
                       point with four exercises
Listening audio: audio/Unit_NN.mp3 (scripts/audio.py, ElevenLabs).
"""
import html
import json
import random
import re
from pathlib import Path

from icons import icon

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
NAME = "In Context · B2"
e = html.escape
G1 = {1: "used to, be used to, get used to", 2: "Gerunds and infinitives", 3: "Comparatives and superlatives",
      4: "so and such", 5: "Obligation and permission", 6: "Relative clauses",
      7: "Present perfect simple and continuous", 8: "Future forms", 9: "Modals of deduction",
      10: "Reported speech", 11: "The passive", 12: "Quantifiers"}
CAST = {1: ("Leo", "Maya"), 2: ("Maya", "Leo"), 3: ("Maya", "Tom"), 4: ("Anna", "Ben"), 5: ("Tom", "Priya"),
        6: ("Tom", "Maya"), 7: ("Maya", "Tom"), 8: ("Maya", "Tom"), 9: ("Priya", "Sam"), 10: ("Sam", "Lola"),
        11: ("Priya", "Tom"), 12: ("Maya", "Tom")}


def load(n):
    s = json.loads((ROOT / "data" / "source" / f"{n:02d}.json").read_text(encoding="utf-8"))
    s.update(json.loads((ROOT / "data" / "units" / f"{n:02d}.json").read_text(encoding="utf-8")))
    return s


# ---------- vocabulary highlighting ----------
def variants(term):
    """'push yourself (to the limit)' -> ['push yourself to the limit', 'push yourself']; 'strict / relaxed' -> both."""
    out = []
    for part in term.split("/"):
        part = re.sub(r"^(a|an|to)\s+", "", part.strip(), flags=re.I)
        full = re.sub(r"[()]", "", part).strip()
        short = re.sub(r"\s*\(.*?\)", "", part).strip()
        for x in (full, short):
            x = re.sub(r"\b(someone|somebody|something|somewhere)\b", r"\\w+", re.escape(x))
            if x and x not in out:
                out.append(x)
    return out


def term_regex(vocab):
    pats = []
    for v in vocab:
        for x in variants(v["term"]):
            words = x.split(r"\ ")
            pats.append(r"\ ".join(w + (r"\w*" if not w.endswith("\\w+") else "") for w in words))
    pats.sort(key=len, reverse=True)
    return re.compile(r"(?<![\w-])(" + "|".join(pats) + r")(?![\w-])", re.I)


def highlight(text, rx):
    return rx.sub(lambda m: f"<mark>{m.group(1)}</mark>", e(text))


# ---------- small builders ----------
def sec(n, title, cls):
    return f'<h3 class="sec {cls}"><span>{n}</span>{e(title)}</h3>'


def exh(letter, text):
    return f'<p class="exh"><b>{letter}</b>{e(text)}</p>'


GAP = re.compile(r"_{3,}([.,;:!?\u201d\"')]*)")


def gap(s):
    """A gap is a line on the text baseline; punctuation straight after it stays on the same line."""
    return GAP.sub(lambda m: f'<span class="nw"><span class="gapl"></span>{m.group(1)}</span>', e(s))


def items(lst, render, side=None):
    return "".join(f'<p class="it"><b class="qn">{i}</b><span class="iq">{render(x)}</span>'
                   + (f'<b class="kw">{e(side(x))}</b>' if side else "") + "</p>" for i, x in enumerate(lst, 1))


def opts(lst):
    row = " row" if sum(len(o) for o in lst) + 4 * len(lst) <= 46 else ""
    return f'<span class="opts{row}">' + "".join(f'<i><b>{"ABCD"[j]}</b>{e(o)}</i>' for j, o in enumerate(lst)) + "</span>"


def mcq(lst):
    return items(lst, lambda q: gap(q["q"]) + opts(q["options"]))


LQ_PRE = re.compile(r"^\(?(multiple choice|short answer|gap-fill|fill (?:in )?the gap|complete(?: the sentence)?|true or false)\)?\s*:?\s*", re.I)
LQ_SUF = re.compile(r"\s*\((short answer|multiple choice|gap-fill)\)\s*$", re.I)
LQ_OPT = re.compile(r"\s+([a-dA-D])\)\s*")


def listen_q(q):
    """Source questions mix a type label, the question and inline options a) b) c); lay them out properly."""
    q = LQ_SUF.sub("", q.strip())
    m = LQ_PRE.match(q)
    kind = m.group(1).lower() if m else ""
    q = LQ_SUF.sub("", q[m.end():] if m else q)
    parts = LQ_OPT.split(q)
    if len(parts) >= 5:  # question, letter, option, letter, option ...
        return gap(parts[0]) + opts([o.strip() for o in parts[2::2]])
    if kind == "true or false":
        return gap(q) + '<span class="tf">True / False</span>'
    return gap(q)


def key_letter(a):
    return re.sub(r"^([a-dA-D])\)\s*", lambda m: m.group(1).upper() + " ", a)


def order(n, seed):
    rnd = random.Random(seed)
    o = list(range(n))
    while any(i == k for i, k in enumerate(o)):
        rnd.shuffle(o)
    return o


def listen_gaps(u, rx):
    """Listen and complete: script lines that contain unit vocabulary, with the phrase blanked out."""
    out = []
    for who, line in u["script"]:
        m = rx.search(line)
        if m and len(out) < 5:
            s = line[:m.start()] + "______" + line[m.end():]
            name = CAST[u["n"]][0 if who == "A" else 1]
            out.append({"s": f"{name}: {s}", "a": m.group(1)})
    return out


# ---------- unit ----------
def unit_html(u):
    n, rx = u["n"], term_regex(u["vocab"])
    out = [sec(1, "Warm-up", "c-warm"),
           f'<div class="task">{exh("", "Discuss these questions with a partner.")}{items(u["warmup"], e)}</div>',
           sec(2, "Vocabulary", "c-voc")]
    for v, x in zip(u["vocab"], u["vocab_extra"]):
        ex = "".join(f"<li>{highlight(s, rx)}</li>" for s in x["ex"])
        out.append(f'<div class="vi"><p class="vt"><b>{e(v["term"])}</b><span class="uz">{e(x["uz"])}</span></p>'
                   f'<p class="vm">{e(v["meaning"])}</p><ul class="vx">{ex}</ul></div>')
    out.append(f'<div class="sample"><p class="sl">{icon("chat")} Sample answer</p><p>{highlight(u["sample"], rx)}</p></div>')
    out.append(f'<div class="task">{exh("", "Your turn. Answer the questions with a partner, using the words in brackets.")}'
               f'{items(u["speaking"], lambda q: re.sub(r"\(try: (.+?)\)$", r"<em>(\1)</em>", e(q)))}</div>')
    # vocabulary practice
    terms = [v["term"] for v in u["vocab"][:6]]
    mo = order(6, n * 13)
    left = "".join(f'<li><b>{i}</b>{e(t)}</li>' for i, t in enumerate(terms, 1))
    right = "".join(f'<li><b>{"abcdef"[j]}</b>{e(u["vocab"][k]["meaning"])}</li>' for j, k in enumerate(mo))
    box = sorted({g["a"] for g in u["vocab_gap"]}, key=str.lower)
    out += [sec(3, "Vocabulary practice", "c-voc"),
            f'<div class="task">{exh("A", "Match the words (1–6) with their meanings (a–f).")}'
            f'<div class="match"><ol>{left}</ol><ol class="r">{right}</ol></div></div>',
            f'<div class="task">{exh("B", "Complete the sentences with words and phrases from the box. Change the form if necessary.")}'
            f'<p class="box">{" · ".join(e(b) for b in box)}</p>{items(u["vocab_gap"], lambda g: gap(g["s"]))}</div>',
            f'<div class="task">{exh("C", "Word formation. Use the word in capitals to form a word that fits the gap.")}'
            f'{items(u["word_form"], lambda w: gap(w["s"]), lambda w: w["w"])}</div>',
            f'<div class="task">{exh("D", "Collocations. Choose the correct word.")}{mcq(u["collocations"])}</div>']
    # reading
    out += [sec(4, "Reading", "c-read"), f'<h4 class="atitle">{e(u["title"])}</h4>']
    out += [f'<p class="art">{highlight(p, rx)}</p>' for p in u["article"]]
    out += [f'<div class="task">{exh("A", "Choose the correct answer, A, B, C or D.")}{mcq(u["reading_mcq"])}</div>',
            f'<div class="task">{exh("B", "Answer the questions in your own words.")}{items(u["article_q"], e)}</div>']
    # grammar 1
    g = u["g1"]
    out += [sec(5, f"Grammar 1 · {G1[n]}", "c-gram")]
    out += [f'<p class="gt">{e(p)}</p>' for p in u["grammar_text"]]
    out.append('<div class="gex"><p class="sl">Examples</p><ul>' + "".join(f"<li>{e(x)}</li>" for x in u["grammar_examples"]) + "</ul></div>")
    out += [f'<div class="task">{exh("A", "Practice. Complete or rewrite the sentences.")}{items(u["grammar_practice"], gap_paren)}</div>',
            f'<div class="task">{exh("B", "Choose the correct option.")}{mcq(g["mcq"])}</div>',
            f'<div class="task">{exh("C", "Spot the error. Each sentence has one mistake. Correct it.")}{items(g["error"], lambda x: e(x["s"]))}</div>',
            f'<div class="task">{exh("D", "Build the sentence. Put the words in the correct order.")}'
            f'{items(g["build"], lambda x: f"<span class=jw>{e(x["w"])}</span>")}</div>']
    # grammar 2
    g = u["g2"]
    out += [sec(6, f"Grammar 2 · {g['title']}", "c-gram2")]
    out += [f'<p class="gt">{e(p)}</p>' for p in g["text"]]
    out.append('<table class="gtab">' + "".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in g["table"]) + "</table>")
    out += [f'<div class="task">{exh("A", "Choose the correct option.")}{mcq(g["mcq"])}</div>',
            f'<div class="task">{exh("B", "Spot the error. Correct the mistake in each sentence.")}{items(g["error"], lambda x: e(x["s"]))}</div>',
            f'<div class="task">{exh("C", "Build the sentence. Put the words in the correct order.")}'
            f'{items(g["build"], lambda x: f"<span class=jw>{e(x["w"])}</span>")}</div>',
            f'<div class="task">{exh("D", "Key word transformation. Complete the second sentence so that it means the same as the first. Use the word given.")}'
            f'{items(g["transform"], lambda x: e(x["s"]) + "<span class=gl2></span>", lambda x: x["k"])}</div>']
    # listening
    lg = listen_gaps(u, rx)
    out += [sec(7, f"Listening · Track {n}", "c-lis"),
            f'<p class="audio">{icon("headphones")} <b>Track {n}</b> audio/Unit_{n:02d}.mp3</p>',
            f'<p class="lint">{e(u["listening_intro"])}</p>',
            f'<div class="task">{exh("A", "Listen and answer the questions.")}{items(u["listening_q"], listen_q)}</div>']
    if lg:
        out.append(f'<div class="task">{exh("B", "Listen again and complete what the speakers say.")}{items(lg, lambda x: gap(x["s"]))}</div>')
    cur, html = "", []
    for x in out:  # give every task the colour of its section
        m = re.match(r'<h3 class="sec (c-[a-z0-9]+)"', x)
        cur = m.group(1) if m else cur
        html.append(x.replace('<div class="task">', f'<div class="task {cur}">', 1))
    return "".join(html), lg


def gap_paren(s):
    return gap(s)


def unit_section(u):
    body, _ = unit_html(u)
    banner = (f'<div class="banner"><div class="girih"></div><div class="bl"><small>IN CONTEXT · B2 · UNIT {u["n"]}</small>'
              f'<h1>{e(u["topic"])}</h1></div><div class="br"><b>{e(u["title"])}</b><span>Speaking · Vocabulary · Reading · Grammar · Listening</span></div></div>')
    return (f'<section class="page flow first" id="u{u["n"]}">{banner}<div class="cols"><div class="col">{body}</div><div class="col"></div></div>'
            f'<footer><span>{NAME} · Unit {u["n"]}</span><span class="pno"></span></footer></section>')


# ---------- front and back matter ----------
def contents(units):
    rows = "".join(f'<tr><td>{u["n"]}</td><td><b>{e(u["topic"])}</b><br><span>{e(u["title"])}</span></td><td>{e(G1[u["n"]])}<br>{e(u["g2"]["title"])}</td>'
                   f'<td class="pg"><i data-ref="u{u["n"]}"></i></td></tr>' for u in units)
    back = "".join(f'<tr><td colspan="3"><b>{h}</b></td><td class="pg"><i data-ref="{r}"></i></td></tr>'
                   for h, r in (("Answer key", "key"), ("Audioscripts", "scripts")))
    steps = [("c-warm", "chat", "Warm-up and speaking", "Discussion questions, a sample answer and personal questions that use the new words."),
             ("c-voc", "book", "Vocabulary", "12 words and phrases with meanings, Uzbek translations and two examples each, then four exercises."),
             ("c-read", "news", "Reading", "An article with the unit's vocabulary highlighted, multiple choice and open questions."),
             ("c-gram", "pen", "Two grammar points", "Clear explanations, examples, multiple choice, spot the error, sentence building and key word transformations."),
             ("c-lis", "headphones", "Listening", "A recorded dialogue (audio/Unit_NN.mp3) with comprehension and listen-and-complete tasks.")]
    cards = "".join(f'<div class="tip {c}"><span class="tipi">{icon(i)}</span><div><b>{h}</b><p>{d}</p></div></div>' for c, i, h, d in steps)
    return ('<section class="page howpage"><div class="banner"><div class="girih"></div><div class="bl"><small>ENGLISH SKILLS COURSE · CEFR B2</small>'
            '<h1>IN CONTEXT</h1></div><div class="br"><b>12 units</b><span>24 grammar points · 144 words · 12 audio tracks</span></div></div>'
            '<p class="lead">Every unit follows the same path: talk about the topic, learn and practise twelve words and phrases, read an article, '
            'study two grammar points, then listen to a recorded conversation. The answer key and all audioscripts are at the back of the book.</p>'
            f'<div class="tips">{cards}</div>'
            '<table class="plan"><tr><th>Unit</th><th>Topic</th><th>Grammar</th><th>Page</th></tr>' + rows + back + '</table>'
            f'<footer><span>{NAME}</span><span class="pno"></span></footer></section>')


def answer_key(units):
    body = ""
    for u in units:
        _, lg = unit_html(u)
        mo = order(6, u["n"] * 13)
        match = "  ".join(f"{i + 1} {'abcdef'[mo.index(i)]}" for i in range(6))
        L = lambda lst, f: " ".join(f"<b>{i}</b> {e(f(x))}" for i, x in enumerate(lst, 1))
        g1, g2 = u["g1"], u["g2"]
        parts = [("Vocabulary A", match), ("Vocabulary B", L(u["vocab_gap"], lambda x: x["a"])),
                 ("Vocabulary C", L(u["word_form"], lambda x: x["a"])), ("Vocabulary D", L(u["collocations"], lambda x: x["a"])),
                 ("Reading A", L(u["reading_mcq"], lambda x: x["a"])),
                 ("Grammar 1 A", L(u["grammar_key"], lambda x: x)), ("Grammar 1 B", L(g1["mcq"], lambda x: x["a"])),
                 ("Grammar 1 C", L(g1["error"], lambda x: x["a"])), ("Grammar 1 D", L(g1["build"], lambda x: x["a"])),
                 ("Grammar 2 A", L(g2["mcq"], lambda x: x["a"])), ("Grammar 2 B", L(g2["error"], lambda x: x["a"])),
                 ("Grammar 2 C", L(g2["build"], lambda x: x["a"])), ("Grammar 2 D", L(g2["transform"], lambda x: x["a"])),
                 ("Listening A", L(u["listening_key"], key_letter))]
        if lg:
            parts.append(("Listening B", L(lg, lambda x: x["a"])))
        body += f'<div class="ka"><h4>Unit {u["n"]} · {e(u["topic"])}</h4>' + "".join(f'<p><span>{h}</span> {t}</p>' for h, t in parts) + "</div>"
    return ('<section class="page flow first" id="key"><div class="banner small"><div class="girih"></div><div class="bl"><small>UNITS 1–12</small>'
            '<h1>ANSWER KEY</h1></div><div class="br"><span>/ = other correct answers</span></div></div>'
            f'<div class="cols"><div class="col"><div class="split">{body}</div></div><div class="col"></div></div>'
            f'<footer><span>{NAME} · Answer key</span><span class="pno"></span></footer></section>')


def scripts(units):
    body = ""
    for u in units:
        names = CAST[u["n"]]
        lines = "".join(f'<p><b>{names[0] if w == "A" else names[1]}:</b> {e(t)}</p>' for w, t in u["script"])
        body += f'<div class="sh">Track {u["n"]} · Unit {u["n"]} · {e(u["topic"])}</div><div class="scr">{lines}</div>'
    return ('<section class="page flow first" id="scripts"><div class="banner small"><div class="girih"></div><div class="bl"><small>TRACKS 1–12</small>'
            '<h1>AUDIOSCRIPTS</h1></div><div class="br"><span>audio/Unit_NN.mp3</span></div></div>'
            f'<div class="cols"><div class="col"><div class="split">{body}</div></div><div class="col"></div></div>'
            f'<footer><span>{NAME} · Audioscripts</span><span class="pno"></span></footer></section>')


def build():
    units = [load(n) for n in range(1, 13)]
    pages = [contents(units)] + [unit_section(u) for u in units] + [answer_key(units), scripts(units)]
    css = "".join((ROOT / "scripts" / f).read_text(encoding="utf-8") for f in ("style.css", "b2.css"))
    fonts = ('<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;600;700;800'
             '&family=Open+Sans:ital,wght@0,400;0,600;0,700;0,800;1,400;1,600&display=block" rel="stylesheet">')
    DIST.mkdir(exist_ok=True)
    (DIST / "mock.html").write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>In Context B2</title>'
                                    f'{fonts}<style>{css}</style></head><body>{"".join(pages)}</body></html>', encoding="utf-8")
    print("units:", len(units), "listening gaps:", [len(unit_html(u)[1]) for u in units])


if __name__ == "__main__":
    build()
