"""Build "Say It Right!": an English pronunciation book for Uzbek learners. It covers reading rules, stress and intonation.

data/units/*.json -> dist/say-it-right.html (render.js prints it to dist/Say_It_Right.pdf, A4).
Every unit is two pages:
  1. rules: sound cards with examples, an "O‘zbeklar uchun diqqat!" box, sentences to read, a tongue twister
  2. exercises
Markup in the text: **bold**, /ipa/ (set in the IPA font), [x] (highlighted letters in an example word),
{syl} (stressed syllable or word: big and coloured), ↗ ↘ (intonation arrows).
"""
import html
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNITS = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "data" / "units").glob("*.json"))]
EXTRA = json.loads((ROOT / "data" / "extra.json").read_text(encoding="utf-8"))
ICONS = json.loads((ROOT / "data" / "icons.json").read_text(encoding="utf-8"))
BOOK = "Say It Right! · Ingliz tili talaffuzi"
e = html.escape

PARTS = {
    "A": ("A QISM", "O‘qish qoidalari va tovushlar", "Reading rules & sounds", "p-a"),
    "B": ("B QISM", "Urg‘u", "Stress", "p-b"),
    "C": ("C QISM", "Intonatsiya", "Intonation", "p-c"),
}
LETTERS = "abcdefgh"
PART_ICON = {"A": "game-icons:open-book", "B": "game-icons:drum", "C": "mdi:sine-wave"}


def svg(ident, cls="ico"):
    ic = ICONS[ident]
    return (f'<svg class="{cls}" viewBox="0 0 {ic["w"]} {ic["h"]}" xmlns="http://www.w3.org/2000/svg" fill="currentColor" '
            f'aria-hidden="true">{ic["body"]}</svg>')


def rich(s):
    """Inline markup -> HTML (escape first)."""
    s = e(s).replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = s.replace("❌", svg("mdi:close-circle", "ico no")).replace("✅", svg("mdi:check-circle", "ico yes"))
    s = re.sub(r"(?<![\w<])/([^/\s][^/]{0,40}?)/", r'<span class="ipa">/\1/</span>', s)
    s = re.sub(r"\[([^\]]+)\]", r'<i class="hl">\1</i>', s)
    s = re.sub(r"\{([^}]+)\}", r'<b class="st">\1</b>', s)
    s = s.replace("↗", '<i class="ar up">↗</i>').replace("↘", '<i class="ar dn">↘</i>')
    return s


def plain(s):
    """Remove markup (for answer keys and audio scripts)."""
    return re.sub(r"[\[\]{}]|\*\*|</?i>", "", s)


def footer(n):
    return f'<footer><span>{e(BOOK)}</span><span class="pno">{n}</span></footer>'


def page(inner, n, cls="", thumb=""):
    th = f'<div class="thumb">{thumb}</div>' if thumb else ""
    return f'<section class="page {cls}">{th}<div class="content">{inner}</div>{footer(n)}</section>'


# ---------------- unit page 1: rules ----------------
def chip(ex):
    word, ipa = ex[0], ex[1]
    note = f'<small>{e(ex[2])}</small>' if len(ex) > 2 and ex[2] else ""
    pat = ""
    if "·" in word and "{" in word:      # stress pattern dots: {pho}·to·graph -> ●○○
        pat = '<span class="pat">' + "".join("●" if "{" in sy else "○" for sy in word.split("·")) + "</span>"
    return f'<span class="chip">{pat}<b>{rich(word)}</b><em class="ipa">{e(ipa)}</em>{note}</span>'


CURVES = {"fall": "M4 8 L28 7 C40 6 46 11 55 20", "rise": "M4 17 L28 18 C40 19 46 12 55 3",
          "fallrise": "M4 5 C16 4 22 19 32 19 C42 19 47 11 55 4", "risefall": "M4 19 C16 19 21 4 31 4 C41 4 46 13 55 20",
          "level": "M4 12 L55 12"}


def curve(kind):
    """A small pitch-line drawing for intonation rules."""
    return (f'<svg class="curve" viewBox="0 0 60 24"><path d="{CURVES[kind]}" fill="none" stroke="currentColor" stroke-width="3.2" '
            f'stroke-linecap="round"/><circle cx="{55}" cy="{CURVES[kind].split()[-1]}" r="3" fill="currentColor"/></svg>')


def rule_card(r):
    sym = f'<span class="sym ipa">{e(r["sym"])}</span>' if r.get("sym") else ""
    cv = curve(r["curve"]) if r.get("curve") else ""
    ex = "".join(chip(x) for x in r.get("ex", []))
    mouth = f'<p class="mouth">{svg("game-icons:lips")} <span>{rich(r["mouth"])}</span></p>' if r.get("mouth") else ""
    return (f'<div class="rule{" wide" if r.get("wide") else ""}"><div class="rh">{sym}{cv}<h2>{rich(r["h"])}</h2></div>'
            f'<p>{rich(r["text"])}</p>{mouth}{f"<div class=chips>{ex}</div>" if ex else ""}</div>')


def unit_head(u, small=False):
    p = PARTS[u["part"]]
    if small:
        return (f'<header class="uhead mini"><div class="ubadge">{u["n"]}</div><div class="ut">'
                f'<h2>{e(u["title"])} <span>— Mashqlar</span></h2></div>{svg("mdi:pencil", "hwm")}</header>')
    return (f'<header class="uhead"><div class="ubadge"><small>UNIT</small>{u["n"]}</div><div class="ut">'
            f'<h1>{e(u["title"])}</h1><p>{e(u["uz"])}</p></div>'
            f'<div class="track">{svg("mdi:headphones")}<b>Track {u["n"]:02d}</b></div>{svg(PART_ICON[u["part"]], "hwm")}</header>')


def p_rules(u):
    rules = "".join(rule_card(r) for r in u["rules"])
    warn = f'<div class="warn"><h2>{svg("mdi:alert-circle")} O‘zbeklar uchun diqqat!</h2><p>{rich(u["warn"])}</p></div>' if u.get("warn") else ""
    say = ""
    if u.get("say"):
        items = "".join(f"<li>{rich(s)}</li>" for s in u["say"])
        say = f'<div class="say"><h2>{svg("mdi:account-voice")} Tinglang va o‘qing</h2><ol>{items}</ol></div>'
    tw = f'<div class="twister"><b>{svg("game-icons:tongue")} Tez aytish</b> <span>{rich(u["twister"])}</span></div>' if u.get("twister") else ""
    return (f'{unit_head(u)}<p class="intro">{rich(u["intro"])}</p><div class="rules">{rules}</div>'
            f'{warn}<div class="bottom">{say}{tw}</div>')


# ---------------- unit page 2: exercises ----------------
def boxes(n, cls="bx"):
    return "".join(f'<i class="{cls}"></i>' for _ in range(n))


def ex_html(x, k):
    t = x["type"]
    head = (f'<div class="exh"><span class="exn">{k}</span><div><b>{rich(x["t"])}</b>'
            f'{f"<small>{rich(x["en"])}</small>" if x.get("en") else ""}</div>{f"<span class=aud>{svg('mdi:headphones')}</span>" if t in ("tick",) or x.get("audio") else ""}</div>')
    it = x.get("items", [])
    if t == "sort":
        bank = "".join(f"<span>{e(w)}</span>" for w in x["words"])
        cols = "".join(f'<div class="scol"><h3>{rich(c)}</h3>{boxes(max(len(a) for a in x["ans"]), "ln")}</div>' for c, a in zip(x["cols"], x["ans"]))
        body = f'<div class="bank">{bank}</div><div class="sort c{len(x["cols"])}">{cols}</div>'
    elif t == "odd":
        body = "<ol class='odd'>" + "".join("<li>" + "".join(f"<span>{rich(w)}</span>" for w in ws) + "</li>" for ws, _ in it) + "</ol>"
    elif t == "choose":
        body = "<ol class='ch'>" + "".join(
            f'<li><span class="q">{rich(q)}</span><span class="opts">' + "".join(f"<span><b>{LETTERS[j]}</b> {rich(o)}</span>" for j, o in enumerate(opts)) + "</span></li>"
            for q, opts, _ in it) + "</ol>"
    elif t == "stress":
        body = "<ol class='stress'>" + "".join(
            "<li>" + "".join(f'<span class="syl"><i class="dot"></i>{e(s)}</span>' for s in w.split("·")) + "</li>" for w, _ in it) + "</ol>"
    elif t == "gap":
        body = "<ol class='gap'>" + "".join(f"<li>{rich(q).replace('___', '<i class=gl></i>')}</li>" for q, _ in it) + "</ol>"
    elif t == "arrow":
        opts = x.get("opts", ["↗", "↘"])
        body = "<ol class='arrow'>" + "".join(
            f'<li><span class="q">{rich(q)}</span><span class="aopts">' + "".join(f"<span>{o}</span>" for o in opts) + "</span></li>" for q, _ in it) + "</ol>"
    elif t == "tick":
        body = "<ol class='tick'>" + "".join(f'<li><span><i class="bx"></i>{e(a)}</span><span><i class="bx"></i>{e(b)}</span></li>' for a, b, _ in it) + "</ol>"
    elif t == "mark":
        body = "<ol class='mark'>" + "".join(f"<li>{e(plain(s))}</li>" for s in it) + "</ol>"
    elif t == "match":
        order = random.Random(k * 7 + len(it)).sample(range(len(it)), len(it))
        left = "".join(f"<li><b>{i + 1}</b> {rich(a)}</li>" for i, (a, _) in enumerate(it))
        right = "".join(f"<li><b>{LETTERS[j]}</b> {rich(it[o][1])}</li>" for j, o in enumerate(order))
        x["_order"] = order
        body = f'<div class="match"><ul>{left}</ul><ul>{right}</ul></div>'
    elif t == "read":
        body = passage(x)
    elif t == "maze":
        rows = "".join("<tr>" + "".join(f"<td>{e(w)}</td>" for w in row) + "</tr>" for row in x["grid"])
        body = f'<div class="maze"><span class="mz s">START</span><table>{rows}</table><span class="mz f">FINISH</span></div>'
    elif t == "link":
        body = "<ol class='mark'>" + "".join(f"<li>{e(sv.replace('‿', ' '))}</li>" for sv in it) + "</ol>"
    else:
        raise ValueError(t)
    return f'<div class="ex ex-{t}">{head}{body}</div>'


GENRES = {"story": "Hikoya", "recipe": "Retsept", "ad": "E’lon", "postcard": "Otkritka", "limerick": "Limerik (hazil she’r)",
          "dialogue": "Dialog", "news": "Yangilik", "message": "Xabar", "poem": "She’r", "speech": "Nutq", "diary": "Kundalik",
          "guide": "Yo‘riqnoma", "interview": "Intervyu", "weather": "Ob-havo"}


def passage(x):
    """A read-aloud text set as a small real-world document (recipe, ad, postcard …)."""
    g = x.get("genre", "story")
    title = f'<h3>{rich(x["title"])}</h3>' if x.get("title") else ""
    text = x["text"]
    if isinstance(text, list):
        if g == "dialogue":
            body = "".join(f'<p class="dl"><b>{e(l.split(":", 1)[0])}</b><span>{rich(l.split(":", 1)[1].strip())}</span></p>' for l in text)
        else:
            body = "".join(f'<p class="vl">{rich(l)}</p>' for l in text)
    else:
        body = "".join(f"<p>{rich(par)}</p>" for par in text.split("\n"))
    return f'<div class="passage g-{g}"><span class="gtag">{GENRES[g]}</span>{title}<div class="ptext">{body}</div></div>'


def p_exercises(u):
    exs = "".join(ex_html(x, k) for k, x in enumerate(u["ex"], 1))
    return f'{unit_head(u, True)}<div class="exs">{exs}</div>'


# ---------------- answer key ----------------
def answers(x):
    t, it = x["type"], x.get("items", [])
    if t == "sort":
        return " · ".join(f"{plain(c)}: {', '.join(a)}" for c, a in zip(x["cols"], x["ans"]))
    if t == "odd":
        return "  ".join(f"{i}) {plain(ws[k])}" for i, (ws, k) in enumerate(it, 1))
    if t == "choose":
        return "  ".join(f"{i}) {LETTERS[a]}" for i, (_, _, a) in enumerate(it, 1))
    if t == "stress":
        out = []
        for i, (w, a) in enumerate(it, 1):
            s = w.split("·")
            s[a] = s[a].upper()
            out.append(f"{i}) {'·'.join(s)}")
        return "  ".join(out)
    if t in ("gap", "arrow"):
        return "  ".join(f"{i}) {a}" for i, (_, a) in enumerate(it, 1))
    if t == "tick":
        return "  ".join(f"{i}) {(a, b)[k]}" for i, (a, b, k) in enumerate(it, 1))
    if t == "mark":
        return "  ".join(f"{i}) " + ", ".join(re.findall(r"\{([^}]+)\}", s)) for i, s in enumerate(it, 1))
    if t == "maze":
        return " → ".join(x["grid"][r][c] for r, c in x["path"])
    if t == "link":
        return "  ".join(f"{i}) {sv}" for i, sv in enumerate(it, 1))
    if t == "match":
        o = x["_order"]
        return "  ".join(f"{i + 1}{LETTERS[o.index(i)]}" for i in range(len(it)))
    return None


def key_pages():
    blocks = []
    for u in UNITS:
        rows = ""
        for k, x in enumerate(u["ex"], 1):
            a = answers(x)
            if a:
                rows += f"<p><b>{k}.</b> {e(a)}</p>"
        blocks.append(f'<div class="kunit {PARTS[u["part"]][3]}"><h2><span>{u["n"]}</span>{e(u["title"])}</h2>{rows}</div>')
    return blocks


# ---------------- front & back matter ----------------
def nest(ident, x, y, size, color):
    """Place an icon inside an illustration."""
    ic = ICONS[ident]
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 {ic["w"]} {ic["h"]}" fill="{color}">{ic["body"]}</svg>')


def bubble(x, y, w, text, fill, color="#fff", size=22, tail="left"):
    tx = x + 14 if tail == "left" else x + w - 26
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="40" rx="14" fill="{fill}"/>'
            f'<path d="M{tx} {y + 38} l6 14 l10 -14z" fill="{fill}"/>'
            f'<text x="{x + w / 2}" y="{y + 27}" text-anchor="middle" font-family="Noto Sans, sans-serif" font-size="{size}" '
            f'font-weight="600" fill="{color}">{e(text)}</text></g>')


def bars(x, y, heights, color, w=9, gap=6):
    return "".join(f'<rect x="{x + i * (w + gap)}" y="{y - h}" width="{w}" height="{h}" rx="4.5" fill="{color}"/>' for i, h in enumerate(heights))


def illustration(kind):
    """Flat SVG scenes built from shapes and open-licence icons."""
    if kind == "cover":
        body = ('<circle cx="205" cy="160" r="118" fill="#ffffff" fill-opacity=".06"/><circle cx="205" cy="160" r="88" fill="#ffffff" fill-opacity=".08"/>'
                + "".join(f'<path d="M{282 + k * 22} {110 - k * 14} q{26 + k * 6} {50 + k * 14} 0 {100 + k * 28}" fill="none" stroke="#F2B705" stroke-opacity="{.9 - k * .25}" stroke-width="7" stroke-linecap="round"/>' for k in range(3))
                + nest("game-icons:shouting", 118, 74, 172, "#ffffff")
                + bubble(18, 40, 86, "/θ/", "#35C29F", "#15203B", 24) + bubble(300, 6, 96, "●○○", "#ffffff", "#15203B", 20, "right")
                + bubble(18, 214, 104, "Really?↗", "#FF6B3D", "#15203B", 18) + bubble(296, 240, 96, "OK.↘", "#ffffff", "#1F4BD8", 20, "right")
                + bars(140, 300, [14, 30, 52, 30, 60, 40, 22, 46, 18], "#F2B705"))
        return f'<svg class="illu" viewBox="0 0 410 310" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
    c = {"A": ("#0E7C66", "#35C29F"), "B": ("#C8470F", "#FF8A57"), "C": ("#2B59C3", "#7EA6FF")}[kind]
    base = (f'<circle cx="205" cy="150" r="128" fill="{c[0]}" fill-opacity=".10"/><circle cx="205" cy="150" r="92" fill="{c[0]}"/>')
    if kind == "A":
        body = (base + nest("game-icons:open-book", 133, 80, 144, "#fff")
                + bubble(8, 30, 70, "ee", c[0], "#fff", 24) + bubble(330, 20, 76, "/iː/", c[1], "#0B3B3B", 22, "right")
                + bubble(14, 200, 76, "th", "#F2B705", "#fff", 24) + bubble(322, 196, 80, "/æ/", "#15203B", "#fff", 22, "right")
                + "".join(f'<g><rect x="{120 + i * 46}" y="262" width="38" height="38" rx="9" fill="#fff" stroke="{c[0]}" stroke-width="3"/>'
                          f'<text x="{139 + i * 46}" y="289" text-anchor="middle" font-family="Bricolage Grotesque, sans-serif" font-size="20" font-weight="700" fill="{c[0]}">{ch}</text></g>'
                          for i, ch in enumerate("abcd")))
    elif kind == "B":
        body = (base + nest("game-icons:drum", 141, 82, 128, "#fff")
                + bubble(6, 36, 92, "● ○ ○", c[0], "#fff", 20) + bubble(310, 28, 98, "○ ● ○", c[1], "#fff", 20, "right")
                + bubble(10, 198, 116, "PHOto", "#15203B", "#fff", 19) + bubble(286, 204, 120, "phoTOgraphy", "#0E7C66", "#fff", 15, "right")
                + bars(128, 302, [16, 54, 20, 18, 60, 22, 16, 50, 18, 14], c[0], 10, 6))
    else:
        body = (base + nest("mdi:microphone", 160, 92, 90, "#fff")
                + '<path d="M40 250 C90 250 110 190 150 190 C190 190 200 260 250 262 C300 264 320 200 372 196" fill="none" stroke="#15203B" stroke-width="8" stroke-linecap="round"/>'
                + '<circle cx="372" cy="196" r="9" fill="#15203B"/>'
                + bubble(6, 30, 120, "Really?↗", "#137A3E", "#fff", 18) + bubble(290, 26, 110, "I see.↘", "#C81E3A", "#fff", 18, "right")
                + bubble(282, 110, 124, "Tea, or…↗", c[1], "#fff", 16, "right"))
    return f'<svg class="illu" viewBox="0 0 410 310" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


PART_INFO = {
    "A": ("Bu qismda siz inglizcha so‘zlarni <b>yozilishiga qarab to‘g‘ri o‘qishni</b> o‘rganasiz: har bir unli va undosh tovush, harf birikmalari, o‘qilmaydigan harflar va so‘z oxiridagi qo‘shimchalar.",
          ["Yangi so‘zni lug‘atsiz o‘qiy olasiz", "44 ta tovushni IPA’da taniysiz", "O‘zbeklar uchun qiyin tovushlarni mashq qilasiz"]),
    "B": ("Bu qismda siz so‘zning <b>qaysi bo‘g‘ini</b> va gapning <b>qaysi so‘zlari</b> kuchli aytilishini o‘rganasiz. Urg‘u noto‘g‘ri bo‘lsa, to‘g‘ri tovushlar ham tushunilmay qoladi.",
          ["So‘z urg‘usi qoidalarini bilasiz", "Kuchsiz shakllarni eshitasiz va aytasiz", "Bog‘langan nutqni tushunasiz"]),
    "C": ("Bu qismda siz <b>ovoz ohangini</b> boshqarishni o‘rganasiz: qachon ko‘tariladi ↗, qachon tushadi ↘. Intonatsiya savolni, ishonchni, hayratni va muloyimlikni bildiradi.",
          ["Savollarni to‘g‘ri ohangda berasiz", "Ro‘yxat va tag savollarni aytasiz", "Urg‘u bilan ma’noni ajratib ko‘rsatasiz"]),
}


def part_opener(key):
    p = PARTS[key]
    desc, goals = PART_INFO[key]
    units = "".join(f'<li><span>{u["n"]}</span>{e(u["title"])}<small>{e(u["uz"])}</small></li>' for u in UNITS if u["part"] == key)
    gl = "".join(f'<li>{svg("mdi:check-circle")} {g}</li>' for g in goals)
    return (f'<div class="popen"><div class="pill">{illustration(key)}</div><div class="pbig">{key}</div>'
            f'<h1>{e(p[1])}</h1><p class="pen">{e(p[2])}</p><p class="pdesc">{desc}</p><ul class="goals">{gl}</ul>'
            f'<ul class="punits">{units}</ul></div>')


def cover():
    blobs = ('<svg class="cbg" viewBox="0 0 210 297" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">'
             '<path d="M112 0 C120 34 160 50 210 40 L210 0 Z" fill="#FFC21A"/>'
             '<path d="M0 176 C26 170 50 196 46 226 C43 250 22 262 0 258 Z" fill="#FF6B3D"/>'
             '<circle cx="204" cy="206" r="24" fill="#19B37E"/>'
             '<circle cx="24" cy="30" r="3" fill="#FFC21A"/><circle cx="34" cy="24" r="1.8" fill="#fff" fill-opacity=".5"/>'
             '<circle cx="186" cy="150" r="2.4" fill="#fff" fill-opacity=".5"/><circle cx="60" cy="268" r="2.2" fill="#FFC21A"/></svg>')
    strip = "".join(f'<div class="{PARTS[k][3]}"><span>{svg(PART_ICON[k])}</span><p><b>{k}</b>{t}</p></div>'
                    for k, t in (("A", "O‘qish qoidalari<br>va 44 tovush"), ("B", "So‘z va gap<br>urg‘usi"), ("C", "Intonatsiya:<br>ovoz ↗ va ↘")))
    return f"""<section class="page cover">{blobs}
 <div class="cbubble"><h1>Say It<br><span>Right!</span></h1></div>
 <div class="cbadge"><b>A1–B2</b>daraja</div>
 <p class="csub">Ingliz tili talaffuzi</p>
 <p class="clevel">O‘qish qoidalari · urg‘u · intonatsiya<br>o‘zbek tilida so‘zlashuvchilar uchun</p>
 <div class="cill">{illustration("cover")}</div>
 <div class="cstrip">{strip}</div>
 <div class="cfoot">24 unit · IPA transkripsiya · o‘zbekcha tushuntirish · audio · javoblar</div>
</section>"""


def intro_page():
    legend = [("/ʃiːp/", "IPA transkripsiya: so‘z qanday <b>aytiladi</b>"), ('<i class="hl">ee</i>', "Qoidaga tegishli harflar"),
              ('<b class="st">pho</b>·to', "Urg‘uli bo‘g‘in yoki so‘z"), ("ˈ", "IPA’da urg‘u belgisi (urg‘uli bo‘g‘indan oldin)"),
              ("ː", "Uzun unli: /iː/, /uː/, /ɑː/"), ('<i class="ar up">↗</i> <i class="ar dn">↘</i>', "Ovoz ko‘tariladi / tushadi"),
              (svg("mdi:headphones"), "Audio trek: tinglang va takrorlang"), (svg("mdi:alert-circle"), "O‘zbek tilida so‘zlashuvchilar ko‘p qiladigan xato"), (svg("game-icons:lips"), "Og‘iz holati: lablar va til qanday turadi"), ('<span class="pat">●○○</span>', "Urg‘u nuqtalari: katta nuqta — urg‘uli bo‘g‘in")]
    lg = "".join(f'<li><span class="lsym">{s}</span><span>{t}</span></li>' for s, t in legend)
    return f"""<h1 class="ptitle">Kitobdan qanday foydalanish</h1>
 <p class="lead">O‘zbek tilida so‘zlar qanday yozilsa, shunday o‘qiladi. Ingliz tilida esa 26 ta harf bor-u, <b>44 ta tovush</b> bor: bitta harf bir necha xil o‘qiladi, ba’zi harflar umuman o‘qilmaydi. Shuning uchun inglizcha so‘zni o‘qish uchun <b>qoidalarni</b> bilish kerak. Bu kitob ana shu qoidalarni o‘zbek tilida, sodda qilib tushuntiradi.</p>
 <ul class="how">
  <li class="p-a"><b>A</b><h2>O‘qish qoidalari va tovushlar</h2><p>Harflar qachon qanday o‘qiladi: qisqa va uzun unlilar, “sehrli E”, harf birikmalari, o‘qilmaydigan harflar, so‘z oxiridagi -s va -ed.</p></li>
  <li class="p-b"><b>B</b><h2>Urg‘u</h2><p>So‘zning qaysi bo‘g‘ini va gapning qaysi so‘zi kuchli aytiladi. Kuchsiz shakllar va bog‘langan nutq: <i>gonna, wanna, a cup of tea</i>.</p></li>
  <li class="p-c"><b>C</b><h2>Intonatsiya</h2><p>Ovozning ko‘tarilishi va tushishi: savollar, ro‘yxatlar, tag savollar, ma’noni ajratib ko‘rsatish va his-tuyg‘u.</p></li>
 </ul>
 <h2 class="sub">Har bir unit — 2 sahifa</h2>
 <div class="steps"><div><b>1-sahifa · Qoida</b><p>Qoida kartalari va misollar (IPA bilan), “O‘zbeklar uchun diqqat!”, o‘qish uchun gaplar va tez aytish.</p></div>
 <div><b>2-sahifa · Mashq</b><p>Saralash, ortiqchasini topish, urg‘uni belgilash, tinglab belgilash, ↗/↘ … Javoblar kitob oxirida.</p></div></div>
 <h2 class="sub">Belgilar</h2><ul class="legend">{lg}</ul>
 <div class="tip">{svg("mdi:lightbulb-on")}<div><b>Maslahat:</b> Har kuni 10 daqiqa ovoz chiqarib o‘qing. Audioni tinglang, to‘xtatib takrorlang, o‘zingizni telefonga yozib oling va solishtiring. Talaffuz — bu mushak mashqi: tilingiz va lablaringiz yangi harakatlarga o‘rganishi kerak!</div></div>"""


def contents_page():
    rows, cur = "", None
    for u in UNITS:
        if u["part"] != cur:
            cur = u["part"]
            p = PARTS[cur]
            rows += f'<li class="ph {p[3]}"><b>{p[0]}</b> {e(p[1])} <small>{e(p[2])}</small></li>'
        rows += (f'<li class="{PARTS[u["part"]][3]}"><span class="cn">{u["n"]}</span><span class="ct">{e(u["title"])}<small>{e(u["uz"])}</small></span>'
                 f'<i class="dots"></i><span class="cp" data-unit="{u["n"]}"></span></li>')
    rows += '<li class="ph p-x"><b>ILOVALAR</b> Appendices</li>'
    for t, ref in (("IPA jadvali: 44 tovush", "ipa"), ("Ko‘p xato aytiladigan 60 so‘z", "words"), ("Javoblar", "key")):
        rows += f'<li class="p-x"><span class="cn">{svg("mdi:star-four-points")}</span><span class="ct">{t}</span><i class="dots"></i><span class="cp" data-ref="{ref}"></span></li>'
    return f'<h1 class="ptitle">Mundarija <small>Contents</small></h1><ul class="toc">{rows}</ul>'


def ipa_pages():
    out = []
    for title, key, cls in (("Unli tovushlar", "vowels", "p-a"), ("Diftonglar", "diphthongs", "p-c"), ("Undosh tovushlar", "consonants", "p-b")):
        cells = "".join(f'<div class="ic"><span class="ipa">{e(s)}</span><b>{rich(w)}</b><em class="ipa">{e(t)}</em><small>{rich(n)}</small></div>'
                        for s, w, t, n in EXTRA[key])
        out.append(f'<div class="ipablk {cls}"><h2>{title}</h2><div class="igrid {key}">{cells}</div></div>')
    return out


def words_page():
    rows = "".join(f'<li><span><b>{e(w)}</b> <em class="ipa">{e(i)}</em></span><small>{rich(n)}</small></li>' for w, i, n in EXTRA["words"])
    return (f'<h1 class="ptitle" id="words">Ko‘p xato aytiladigan 60 so‘z <small>Words we often get wrong</small></h1>'
            f'<p class="lead">Bu so‘zlar yozilishiga qarab noto‘g‘ri o‘qiladi. Har birini audio yoki lug‘at bilan tekshirib, 3 marta ovoz chiqarib ayting.</p><ul class="wl">{rows}</ul>')


def build():
    pages, n = [], 1
    pages.append(cover())
    n += 1
    pages.append(page(intro_page(), n, "intro"))
    n += 1
    pages.append(page(contents_page(), n, "contents"))
    cur = None
    for u in UNITS:
        cls = PARTS[u["part"]][3]
        if u["part"] != cur:
            cur = u["part"]
            n += 1
            pages.append(page(part_opener(cur), n, f"opener {cls}", cur))
        n += 1
        pages.append(page(p_rules(u), n, f"unit rules {cls}", u["part"]).replace('<section class="page', f'<section id="u{u["n"]}" class="page', 1))
        n += 1
        pages.append(page(p_exercises(u), n, f"unit exer {cls}", u["part"]))
    ipa = ipa_pages()
    n += 1
    pages.append(page(f'<h1 class="ptitle" id="ipa">IPA jadvali: 44 tovush <small>The sounds of English</small></h1>'
                      f'<p class="lead">Har bir tovush uchun misol so‘z va o‘zbekcha izoh. Track 00 da hamma tovushlar misol so‘zlar bilan o‘qilgan.</p>{ipa[0]}{ipa[1]}', n, "ipa"))
    n += 1
    pages.append(page(ipa[2], n, "ipa"))
    n += 1
    pages.append(page(words_page(), n, "words"))
    kb = key_pages()
    for i, chunk in enumerate(kb[j:j + 8] for j in range(0, len(kb), 8)):
        n += 1
        title = '<h1 class="ptitle" id="key">Javoblar <small>Answer key</small></h1>' if i == 0 else ""
        pages.append(page(f'{title}<div class="keys">{"".join(chunk)}</div>', n, "key"))
    css = (ROOT / "scripts" / "style.css").read_text(encoding="utf-8")
    doc = f"""<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><title>Say It Right!</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Nunito+Sans:ital,opsz,wght@0,6..12,400;0,6..12,600;0,6..12,700;0,6..12,800;0,6..12,900;1,6..12,400&family=Noto+Sans:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{"".join(pages)}</body></html>"""
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist" / "say-it-right.html").write_text(doc, encoding="utf-8")
    print("pages:", len(pages), "units:", len(UNITS))


if __name__ == "__main__":
    build()
