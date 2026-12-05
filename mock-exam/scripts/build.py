"""Build the Multilevel Mock Exam (Listening + Reading + Writing) in the official paper layout.

Sources
  Listening : ../mock-book/data/listening-10.json (+ official answers in ../mock-book/data/keys/official.json, mock "10")
  Reading   : data/reading.json  (Part 1 "Olivia", Parts 2–4 from Part234.pdf, Part 5 from Exam Reading Part-5.pdf)
  Writing   : WRITING below

Output (dist/): 1_listening.html, 2_reading.html, 3_writing.html, 4_answer_sheet.html, 5_writing_sheet.html,
                answer_key.html -> rendered to PDF by scripts/render.js and merged by scripts/merge.py
"""
import base64
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT.parent / "mock-book"
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)
MOCK = 10                                     # listening source = mock-book listening-10
TITLE = "Multilevel Mock Exam"
e = html.escape

LISTENING = json.loads((BOOK / "data" / f"listening-{MOCK}.json").read_text(encoding="utf-8"))
L_KEY = json.loads((BOOK / "data" / "keys" / "official.json").read_text(encoding="utf-8"))[str(MOCK)]["listening"]
R = json.loads((ROOT / "data" / "reading.json").read_text(encoding="utf-8"))

WRITING = {
    "situation": "You often swim at AquaZone Sports Complex, especially in the summer. The facility has announced a "
                 "two-week closure of the pool for maintenance, and they’re seeking members’ suggestions.",
    "letter": ["Dear member,",
               "Our swimming pool will be closed for two weeks starting next Monday due to scheduled maintenance. "
               "We apologize for the inconvenience and would like to know how we can make up for the lost time.",
               "Sincerely,", "The Manager."],
    "t11": ("Task 1.1 – Informal Letter", "Write to your friend about the pool closure. Share how you feel and what you hope the club will do.",
            "Write about 50 words."),
    "t12": ("Task 1.2 – Formal Letter", "Write a letter to the manager expressing your opinion and suggesting alternatives during the maintenance.",
            "Write 120–150 words."),
    "t2": ("Are exams the best way to test students’ knowledge?", "Post your response, giving reasons and examples.",
           "Write 180–200 words."),
}


def uri(p):
    p = Path(p)
    mime = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def md(s):
    """Escape, then: **bold**, *italic*, gaps '(n)____' or '(n) ___' -> numbered gap."""
    s = e(str(s), quote=False)
    s = re.sub(r"\((\d+)\)\s*_{2,}", r'<b class="gn">(\1)</b> <span class="gap"></span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    return s.replace("\n", "<br>")


def opt_split(o):
    m = re.match(r"([A-J])\)\s*(.*)", o)
    return (m.group(1), m.group(2)) if m else ("", o)


# ---------------------------------------------------------------- shared paper pieces
LOGO = uri(BOOK / "assets" / "brand" / "logo_blue.png")
LOGO_RED = uri(BOOK / "assets" / "brand" / "logo_red.png")


def cover(paper, name, parts_html, rules, pages):
    return f"""
<section class="cover">
  <div class="org">
    <div><img src="{LOGO}" alt="Impulse"></div>
    <div class="orgr">MULTILEVEL MOCK EXAMINATION<br><span>Practice test in the format of the CEFR Multilevel exam</span></div>
  </div>
  <div class="ctitle">
    <p>CHET TILLARNI BILISH DARAJASINI BAHOLASH — SINOV IMTIHONI</p>
    <p>TIL: INGLIZ</p>
    <p class="gapline"></p>
    <p>MULTILEVEL MOCK EXAM</p>
    <p>ASSESSMENT OF FOREIGN LANGUAGE PROFICIENCY (CEFR)</p>
    <p>LANGUAGE: ENGLISH</p>
  </div>
  <hr>
  <h1>PAPER {paper}: {name}</h1>
  {parts_html}
  {rules}
  <div class="caps">
    <p>FOLLOW THE INSTRUCTIONS OF THE INVIGILATORS!</p>
    <p>AT THE END OF THE PAPER, THE QUESTION PAPER WILL BE COLLECTED BY THE INVIGILATOR.</p>
    <p>NO MATERIALS CAN BE REMOVED FROM THE EXAMINATION ROOM.</p>
    <p>DO NOT OPEN THE QUESTION PAPER UNTIL YOU ARE TOLD TO DO SO!</p>
  </div>
  <div class="sign">
    <div><p>Please write your full name here:</p><i></i><p><em>(Candidate’s full name)</em></p></div>
    <div><p>Please sign here:</p><i></i><p><em>(Signature)</em></p></div>
  </div>
  <hr>
  <p class="booklet">The test booklet consists of {pages} printed pages</p>
</section>"""


def parts_table(rows):
    """rows: list of (left, right) strings (right may be '')."""
    body = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    return f'<table class="ptab">{body}</table>'


def head(label, ins, extra=""):
    ins_html = "".join(f"<p>{md(x)}</p>" for x in ins)
    return f'<h2>{label}</h2><div class="ins">{ins_html}</div>{extra}'


def mcq(items, cls=""):
    out = ""
    for it in items:
        q = f'<p class="qq"><b>{it["n"]}.</b> {md(it["q"])}</p>' if it.get("q") else ""
        opts = "".join(f'<li><b>{L})</b> {md(t)}</li>' for L, t in map(opt_split, it["options"]))
        if it.get("q"):
            out += f'<div class="q {cls}">{q}<ul>{opts}</ul></div>'
        else:                                   # listening part 1: number left, options stacked
            out += f'<div class="q side"><b class="qn">{it["n"]}.</b><ul>{opts}</ul></div>'
    return out


def page_doc(title, body, extra_css=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{e(title)}</title>
<link rel="stylesheet" href="paper.css"><style>{extra_css}</style></head><body>{body}</body></html>"""


# ---------------------------------------------------------------- LISTENING
def build_listening():
    P = {p["part"]: p["blocks"] for p in LISTENING["parts"]}

    def blocks(part, kind):
        return [b for b in P[part] if b["type"] == kind]

    def ins(part):
        return blocks(part, "instruction")[0]["text"]

    html_ = cover(1, "LISTENING", parts_table([
        ("<b>Part 1:</b> Questions 1-8;", "<b>Part 4:</b> Questions 19-23;"),
        ("<b>Part 2:</b> Questions 9-14;", "<b>Part 5:</b> Questions 24-29;"),
        ("<b>Part 3:</b> Questions 15-18;", "<b>Part 6:</b> Questions 30-35."),
    ]).replace("<table", '<p class="lead">The Listening Paper consists of <b>SIX</b> parts.</p><table', 1),
        """<p>Each question carries <b>ONE</b> mark.</p><p>You will hear each recording <b>twice</b>.</p>
           <p>Total listening time: approx. <b>35 minutes</b>.</p>
           <p>At the end of the Listening Paper, you will have to transfer your answers to the Answer Sheet.
           You will be allowed <b>10 minutes</b> extra time to do this.</p>""", "6 (six)")

    # Part 1
    p1 = ins(1).replace(" Mark your answers on the answer sheet.", "")
    html_ += ('<section class="pb">' + head("Part 1", [f"*{p1}*", "*Mark your answers on the answer sheet.*"])
              + '<div class="l1">' + mcq(blocks(1, "mcq")[0]["items"]) + "</div></section>")

    # Part 2 + Part 3
    n2 = blocks(2, "notes")[0]
    lines = "".join(f"<p>{md(l.lstrip('▪ ').strip())}</p>" for l in n2["lines"])
    html_ += ('<section class="pb">' + head("Part 2", ["*You will hear someone giving a talk. For each question, fill in the missing information in the numbered space.*",
                                                       "*Write ONE WORD and / or A NUMBER for each answer.*"])
              + f'<div class="notepad"><h3>{e(n2["title"])}</h3>{lines}</div>')
    m3 = blocks(3, "matching")[0]
    html_ += (head("Part 3", ["*You will hear people speaking in different situations. Match each speaker (15-18) to the description about "
                              "living and studying far from home (A-F). There are TWO EXTRA options which you do not need to use.*",
                              "*Mark your answers on the answer sheet.*"])
              + '<div class="match"><div>' + "".join(f"<p>{md(x)}</p>" for x in m3["left"]) + '</div><div>'
              + "".join(f"<p>{md(x)}</p>" for x in m3["right"]) + "</div></div></section>")

    # Part 4 (the map shows places A–I)
    img = blocks(4, "image")[0]
    labels = "".join(f"<p>{md(x)} …</p>" for x in blocks(4, "lines")[0]["items"])
    html_ += ('<section class="pb">' + head("Part 4", ["*You will hear someone giving a talk. Label the places (19-23) on the map (A-I). "
                                                       "There are FOUR extra options which you do not need to use.*",
                                                       "*Mark your answers on the answer sheet.*"])
              + f'<div class="map"><img src="{uri(BOOK / "assets" / img["src"])}"></div><div class="labels">{labels}</div></section>')

    # Part 5
    body5 = ""
    for b in P[5][1:]:
        if b["type"] == "subtitle":
            t, _, ctx = b["text"].partition("\n")
            body5 += f'<div class="extract">{e(t)}</div>' + (f'<p class="ctx">{md(ctx)}</p>' if ctx else "")
        elif b["type"] == "mcq":
            body5 += mcq(b["items"])
    html_ += ('<section class="pb">' + head("Part 5", ["*You will hear three extracts. Choose the correct answer (A, B or C) for each question (24-29). "
                                                       "There are TWO questions for each extract.*", "*Mark your answers on the answer sheet.*"])
              + body5 + "</section>")

    # Part 6
    n6 = blocks(6, "notes")[0]
    lines6 = "".join(f"<p>{md(l)}</p>" for l in n6["lines"])
    html_ += ('<section class="pb">' + head("Part 6", ["*You will hear a part of a lecture. For each question, fill in the missing information in the numbered space.*",
                                                       "*Write no more than ONE WORD for each answer.*"])
              + f'<h3 class="ttl">{e(n6["title"])}</h3><div class="lec">{lines6}</div>'
              + '<div class="endnote"><p>THIS IS THE END OF THE LISTENING PAPER.</p><p>TRANSFER YOUR ANSWERS TO THE ANSWER SHEET.</p>'
                '<p>YOU HAVE TEN MINUTES TO DO SO.</p></div></section>')
    (DIST / "1_listening.html").write_text(page_doc("Listening", html_), encoding="utf-8")


# ---------------------------------------------------------------- READING
def build_reading():
    html_ = cover(2, "READING", parts_table([
        ("<b>Part 1:</b> Questions 1-6;", "<b>Part 4:</b> Questions 21-29;"),
        ("<b>Part 2:</b> Questions 7-14;", "<b>Part 5:</b> Questions 30-35."),
        ("<b>Part 3:</b> Questions 15-20;", ""),
    ]).replace("<table", '<p class="lead">The Reading Paper consists of <b>FIVE</b> parts.</p><table', 1),
        """<p>Each question carries <b>ONE</b> mark.</p><p>Total time allowed: <b>1 hour</b></p>
           <p>You may write on the question paper if you wish, but you must transfer your answers to the Answer Sheet
           within the time limit. No extra time is allowed to do so.</p>""", "9 (nine)")

    p1, p2, p3, p4, p5 = R["part1"], R["part2"], R["part3"], R["part4"], R["part5"]
    # Part 1 + Part 2 statements
    html_ += ('<section class="pb">' + head("PART 1", ["*Read the text. Fill in each gap with ONE word. You must use a word which is somewhere in the rest of the text.*"])
              + f'<h3 class="ttl">{e(p1["title"])}</h3>' + "".join(f'<p class="art">{md(x)}</p>' for x in p1["paragraphs"])
              + head("PART 2", ["*Read the texts 7-14 and the statements A-J. Decide which text matches with the situation described in the statements.*",
                                "*Each statement can be used ONCE only. There are TWO extra statements which you do not need to use.*",
                                "*Mark your answers on the answer sheet.*"])
              + '<div class="stmts">' + "".join(f'<p><b>{L})</b> {md(t)}</p>' for L, t in map(opt_split, p2["statements"])) + "</div></section>")

    # Part 2 adverts: 7–10 left, 11–14 right
    def ad(a):
        ls = "".join(f"<p>{md(x)}</p>" for x in a["lines"])
        return (f'<div class="adrow"><b class="adn">{a["n"]}</b><div class="ad" style="background:{a["color"]}">'
                f'<h4>{e(a["title"])}</h4>{ls}</div></div>')
    ads = p2["adverts"]
    html_ += ('<section class="pb"><div class="ads"><div>' + "".join(ad(a) for a in ads[:4]) + "</div><div>"
              + "".join(ad(a) for a in ads[4:]) + "</div></div></section>")

    # Part 3
    roman = ["I", "II", "III", "IV", "V", "VI"]
    heads = "".join(f"<p>{md(h)}</p>" for h in p3["headings"])
    qs = "".join(f"<p><b>{15 + i}.</b>&nbsp;&nbsp; Paragraph {r}</p>" for i, r in enumerate(roman))
    paras = [f'<div class="para"><b>{r}.</b><p>{md(t)}</p></div>' for r, t in zip(roman, p3["paragraphs"])]
    html_ += ('<section class="pb">' + head("PART 3", ["*Read the text and choose the correct heading for each paragraph from the list of headings below. "
                                                       "There are more headings than paragraphs, so you will not use all of them. You cannot use any heading more than once.*",
                                                       "*Mark your answers on the answer sheet.*"])
              + f'<div class="heads"><div class="hbox"><h4>List of headings:</h4>{heads}</div><div class="hq">{qs}</div></div>'
              + f'<h3 class="ttl">{e(p3["title"])}</h3>' + "".join(paras[:2]) + "</section>"
              + '<section class="pb">' + "".join(paras[2:]) + "</section>")

    # Part 4
    html_ += ('<section class="pb">' + head("PART 4", ["*Read the following text for questions 21-29.*"])
              + f'<h3 class="ttl">{e(p4["title"])}</h3>' + "".join(f'<p class="art ind">{md(x)}</p>' for x in p4["paragraphs"]) + "</section>")
    tf = "".join(f'<div class="q"><p class="qq"><b>{t["n"]}.</b> {md(t["q"])}</p><p class="tf">A) True&nbsp;&nbsp;&nbsp; B) False&nbsp;&nbsp;&nbsp; C) No Information</p></div>'
                 for t in p4["tfni"])
    html_ += ('<section class="pb"><div class="ins"><p><i>For questions 21-24, choose the correct answer A, B, C, or D. Mark your answers on the answer sheet.</i></p></div>'
              + mcq(p4["mcq"])
              + '<div class="ins sp"><p><i>For questions 25-29, decide if the following statements agree with the information given in the text. '
                'Mark your answers on the answer sheet.</i></p></div>' + tf + "</section>")

    # Part 5
    html_ += ('<section class="pb">' + head("PART 5", ["*Read the following text for questions 30-35.*"])
              + f'<h3 class="ttl">{e(p5["title"])}</h3>' + "".join(f'<p class="art">{md(x)}</p>' for x in p5["paragraphs"]) + "</section>")
    html_ += ('<section class="pb"><div class="ins"><p><i>For questions 30-33, fill in the missing information in the numbered spaces.</i></p>'
              '<p><i>Write no more than ONE WORD and / or A NUMBER for each question.</i></p></div>'
              + '<div class="gaps">' + "".join(f"<p>{md(g)}</p>" for g in p5["gaps"]) + "</div>"
              + '<div class="ins sp"><p><i>For questions 34-35, choose the correct answer A, B, C, or D. Mark your answers on the answer sheet.</i></p></div>'
              + mcq(p5["mcq"])
              + '<div class="endnote"><p>THIS IS THE END OF THE READING PAPER.</p></div></section>')
    (DIST / "2_reading.html").write_text(page_doc("Reading", html_), encoding="utf-8")


# ---------------------------------------------------------------- WRITING
def build_writing():
    W = WRITING
    html_ = cover(3, "WRITING", parts_table([
        ("<b>Part 1:</b> Task 1.1 (about 50 words);", "<b>Part 2:</b> Task 2 (180-200 words)."),
        ("<b>Part 1:</b> Task 1.2 (120-150 words);", ""),
    ]).replace("<table", '<p class="lead">The Writing Paper consists of <b>TWO</b> parts.</p><table', 1),
        """<p>Total time allowed: <b>1 hour</b></p>
           <p>Write your answers on the Writing Answer Sheet. Write clearly in pen. Count your words and write the number in the box
           at the end of each task.</p><p>Answers that are much shorter than the required length will lose marks.</p>""", "3 (three)")
    letter = "".join(f"<p>{md(x)}</p>" for x in W["letter"])
    html_ += ('<section class="pb">' + head("PART 1", [])
              + f'<p class="art"><i>{md(W["situation"])}</i></p>'
              + f'<div class="letter">{letter}</div>'
              + f'<div class="task"><h4>{md(W["t11"][0])}</h4><p>{md(W["t11"][1])}</p><p><b>{md(W["t11"][2])}</b></p></div>'
              + f'<div class="task"><h4>{md(W["t12"][0])}</h4><p>{md(W["t12"][1])}</p><p><b>{md(W["t12"][2])}</b></p></div></section>')
    html_ += ('<section class="pb">' + head("PART 2", [])
              + '<p class="art"><i>You are participating in an online discussion for educators and students. The moderator has posted this question:</i></p>'
              + f'<div class="letter post"><p class="pq">{md(W["t2"][0])}</p></div>'
              + f'<div class="task"><h4>Task 2</h4><p>{md(W["t2"][1])}</p><p><b>{md(W["t2"][2])}</b></p></div>'
              + '<div class="endnote"><p>THIS IS THE END OF THE WRITING PAPER.</p></div></section>')
    (DIST / "3_writing.html").write_text(page_doc("Writing", html_), encoding="utf-8")


# ---------------------------------------------------------------- ANSWER SHEET (official layout, red)
MAP_LETTERS = "ABCDEFGHI"           # Mock 10 map has places A–I


def answer_sheet():
    def bubbles(nums, letters, two=False):
        def row(q):
            return f'<div class="bq"><b>{q}</b>' + "".join(f"<i>{L}</i>" for L in letters) + "</div>"
        if two:
            half = (len(nums) + 1) // 2
            return f'<div class="bcols"><div>{"".join(row(q) for q in nums[:half])}</div><div>{"".join(row(q) for q in nums[half:])}</div></div>'
        return "".join(row(q) for q in nums)

    def boxes(nums, cells=13):
        return "".join(f'<div class="bx"><b>{q}</b>' + "<i></i>" * cells + "</div>" for q in nums)

    def grp(label, inner, cls="", note=""):
        n = f'<p class="gnote">{note}</p>' if note else ""
        return f'<div class="grp {cls}"><span class="gl">{label}</span><div class="gi">{n}{inner}</div></div>'

    example = ('<div class="ex"><p>LOTIN BOSMA KATTA HARFLARDA YOZING<br>НАПИШИТЕ ЛАТИНСКИМИ<br>БОЛЬШИМИ ПРОПИСНЫМИ БУКВАМИ</p>'
               '<div class="exb">' + "".join(f"<i>{c}</i>" for c in "EXAMPLE") + "<i></i></div></div>")
    abc, r = "ABC", range
    listening = (grp("1-QISM / ЧАСТЬ 1", bubbles(list(r(1, 9)), abc, True), "w")
                 + example + grp("2-QISM / ЧАСТЬ 2", boxes(r(9, 15)))
                 + grp("3-QISM / ЧАСТЬ 3", bubbles(list(r(15, 19)), "ABCDEF"), "w")
                 + grp("4-QISM / ЧАСТЬ 4", bubbles(list(r(19, 24)), MAP_LETTERS), "w")
                 + grp("5-QISM / ЧАСТЬ 5", bubbles(list(r(24, 30)), abc, True), "w")
                 + example + grp("6-QISM / ЧАСТЬ 6", boxes(r(30, 36))))
    reading = (example + grp("1-QISM / ЧАСТЬ 1", boxes(r(1, 7)))
               + grp("2-QISM / ЧАСТЬ 2", bubbles(list(r(7, 15)), "ABCDEFGHIJ"), "w")
               + grp("3-QISM / ЧАСТЬ 3", bubbles(list(r(15, 21)), "ABCDEFGH"), "w")
               + grp("4-QISM / ЧАСТЬ 4", '<div class="bcols"><div><p class="gnote">21–24: A B C D</p>' + bubbles(list(r(21, 25)), "ABCD")
                     + '</div><div><p class="gnote">25–29: A True · B False · C NI</p>' + bubbles(list(r(25, 30)), abc) + "</div></div>", "w")
               + example + grp("5-QISM / ЧАСТЬ 5", boxes(r(30, 34)) + bubbles([34, 35], "ABCD")))
    code = "".join('<div class="kc"><i class="kh"></i>' + "".join(f"<i>{d}</i>" for d in "1234567890") + "</div>" for _ in range(5))
    marks = '<div class="marks">' + "<i></i>" * 46 + "</div>"
    body = (f'<section class="asheet">{marks}<div class="frame">'
            f'<div class="ahead"><img src="{LOGO_RED}" alt="Impulse"><div><small>JAVOBLAR VARAQASI / ЛИСТ ОТВЕТОВ</small>'
            f'<h1>Multilevel Answersheet</h1></div><span class="mk">MOCK EXAM</span></div>'
            f'<div class="atop"><div class="al"><p>DOIRACHANI BO‘YASH NAMUNASI / ОБРАЗЕЦ ЗАКРАШИВАНИЯ КРУЖОЧКОВ</p>'
            f'<p class="c">To‘g‘ri / Правильно <span class="dot"></span>&nbsp;&nbsp;&nbsp; Noto‘g‘ri / Неправильно <span class="bad">✓</span><span class="bad">✕</span></p>'
            f'<p class="warn">DIQQAT! NOMZOD CHETLASHTIRILGANDA NAZORATCHI TOMONIDAN TO‘LDIRILADI.<br>ВНИМАНИЕ! ЗАПОЛНЯЕТСЯ НАБЛЮДАТЕЛЕМ ПРИ ОТСТРАНЕНИИ.</p>'
            f'<i class="ln"></i><i class="ln"></i><p class="cap">(Chetlashtirish sababi / Причина отстранения)</p>'
            f'<i class="ln"></i><p class="cap">Guruh nazoratchisining F.I.O / Ф.И.О наблюдателя группы</p><p class="cap r">Imzo / Подпись</p></div>'
            f'<div class="am"><span class="vl">Maxsus kod / Специальный код</span><div class="code">{code}</div></div>'
            f'<div class="ar"><i class="ln"></i><p class="cap">(Familiyasi / Фамилия)</p><i class="ln"></i><p class="cap">(Ismi / Имя)</p>'
            f'<i class="ln"></i><p class="cap">(Otasining ismi / Отчество)</p><i class="ln s"></i><p class="cap">Imzo / Подпись</p></div></div>'
            f'<div class="abody"><div class="sk"><h2>Tinglab tushunish / Аудирование</h2>{listening}</div>'
            f'<div class="sk"><h2>O‘qish / Чтение</h2>{reading}</div></div></div>'
            f'<p class="handle">@cefr_impulse</p></section>')
    (DIST / "4_answer_sheet.html").write_text(page_doc("Answer sheet", body, "@page{margin:0}"), encoding="utf-8")


def writing_sheet():
    def block(title, sub, n_lines, words):
        lines = "<i></i>" * n_lines
        return (f'<div class="wblock"><div class="wbh"><b>{title}</b><span>{sub}</span></div><div class="wl">{lines}</div>'
                f'<div class="wc">Number of words / So‘zlar soni: <i></i></div></div>')
    top = ('<div class="whead"><img src="' + LOGO_RED + '"><div><small>YOZMA ISH JAVOBLAR VARAQASI / ЛИСТ ОТВЕТОВ (ПИСЬМО)</small>'
           '<h1>Writing Answer Sheet</h1></div><span class="mk">MOCK EXAM</span></div>'
           '<div class="wname"><div><i></i><p>(Familiyasi, ismi / Фамилия, имя)</p></div><div><i></i><p>(Imzo / Подпись)</p></div></div>')
    p1 = (f'<section class="wsheet">{top}'
          + block("PART 1 · Task 1.1 — Informal letter", "about 50 words", 7, 50)
          + block("PART 1 · Task 1.2 — Formal letter", "120–150 words", 19, 150) + "</section>")
    p2 = (f'<section class="wsheet">{top}' + block("PART 2 · Task 2 — Online discussion post", "180–200 words", 30, 200) + "</section>")
    p3 = ('<section class="wsheet"><div class="wbh cont"><b>Task 2 — continued / davomi</b><span>Use only if you need more space</span></div>'
          '<div class="wl">' + "<i></i>" * 32 + '</div><div class="wc">Total words, Task 2 / Jami so‘zlar: <i></i></div>'
          '<div class="score"><b>For examiner use only</b><span>Task 1.1</span><i></i><span>Task 1.2</span><i></i><span>Task 2</span><i></i>'
          '<span>Total</span><i></i></div></section>')
    (DIST / "5_writing_sheet.html").write_text(page_doc("Writing answer sheet", p1 + p2 + p3, "@page{margin:0}"), encoding="utf-8")


# ---------------------------------------------------------------- ANSWER KEY (teacher)
def answer_key():
    def table(key, labels):
        rows = ""
        for part, val in key.items():
            cells = ""
            for m in re.finditer(r"(\d+)\s+(.+?)(?=\s{2,}\d+\s|$)", val):
                cells += f'<span class="kc2"><b>{m.group(1)}</b> {e(m.group(2))}</span>'
            rows += f"<tr><th>Part {part}<small>{labels[int(part) - 1]}</small></th><td>{cells}</td></tr>"
        return f'<table class="key">{rows}</table>'
    lab_l = ["Questions 1–8", "Questions 9–14", "Questions 15–18", "Questions 19–23 (map A–I)", "Questions 24–29", "Questions 30–35"]
    lab_r = ["Questions 1–6", "Questions 7–14", "Questions 15–20", "Questions 21–29 (25–29: A True · B False · C NI)", "Questions 30–35"]
    body = (f'<section class="keyp"><div class="khead"><img src="{LOGO}"><div><small>FOR THE TEACHER — DO NOT HAND OUT</small>'
            f'<h1>{TITLE} · Answer Key</h1></div></div>'
            f'<h2>Paper 1 · Listening</h2>{table(L_KEY, lab_l)}'
            f'<h2>Paper 2 · Reading</h2>{table(R["key"], lab_r)}'
            '<h2>Paper 3 · Writing</h2><table class="key wk">'
            '<tr><th>Task 1.1<small>Informal letter</small></th><td>About 50 words. Friendly tone to a friend; feelings about the pool closure; what they hope the club will do.</td></tr>'
            '<tr><th>Task 1.2<small>Formal letter</small></th><td>120–150 words. To the manager: polite opening, opinion on the closure, concrete alternatives '
            '(e.g. access to another pool, extended gym/sauna hours, fee reduction or membership extension), formal closing.</td></tr>'
            '<tr><th>Task 2<small>Discussion post</small></th><td>180–200 words. Clear position on whether exams are the best way to test knowledge, '
            'two or more reasons supported by examples, balanced view and conclusion.</td></tr></table>'
            '<p class="knote">Scoring: Listening 35 + Reading 35 questions, one mark each. Spelling must be correct for gap-fill answers. '
            'Reading Q31 accepts “confusions” or “misunderstandings” (both are in the text).</p></section>')
    (DIST / "answer_key.html").write_text(page_doc("Answer key", body, "@page{margin:14mm 16mm}"), encoding="utf-8")


if __name__ == "__main__":
    (DIST / "paper.css").write_text((ROOT / "scripts" / "paper.css").read_text(encoding="utf-8"), encoding="utf-8")
    build_listening()
    build_reading()
    build_writing()
    answer_sheet()
    writing_sheet()
    answer_key()
    print("html written to", DIST)
