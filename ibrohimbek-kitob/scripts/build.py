# -*- coding: utf-8 -*-
"""Build dist/mock.html for the Ibrohimbek monograph (A4, text column + margin column, paginated by render.js).

Structure: cover · title · annotation · contents · preface · intro · Part I–III (part divider, chapter openers,
chapters) · conclusion · appendices · bibliography · back cover. Content lives in scripts/content.py and
scripts/chapters/c*.py.
"""
import base64
import importlib
import math
import re
from io import BytesIO
from pathlib import Path

import qrcode
import qrcode.image.svg
from PIL import Image, ImageOps

import content as C
import motif as M

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
DIST = ROOT / "dist"
YEAR = re.compile(r"(?<![\d№.,])(1[78]\d\d|19\d\d|20[0-2]\d)(?![\d])")


# ------------------------------------------------------------------ text helpers
def uz(t):
    t = re.sub(r"(?<=[oOgG])'", "\u2018", t)
    t = t.replace("'", "\u2019")
    t = re.sub(r"\[((?:V?\d+)(?:[–,-]\s?V?\d+)*)\]", r'<sup class="ref">\1</sup>', t)
    return t


def strip_tags(t):
    return re.sub(r"<[^>]+>|\[[^\]]*\]", "", t)


_cache = {}


def uri(path, max_w=1500, gray=False, sepia=False, q=85):
    key = (str(path), max_w, gray, sepia)
    if key in _cache:
        return _cache[key]
    p = Path(path)
    if p.suffix == ".png" and not (gray or sepia):
        im = Image.open(p)
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        b = BytesIO()
        im.save(b, "PNG", optimize=True)
        out = "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
    else:
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        if gray or sepia:
            im = ImageOps.grayscale(im)
            im = ImageOps.colorize(im, "#1E1C1A", "#F6EEDC") if sepia else im.convert("RGB")
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        b = BytesIO()
        im.save(b, "JPEG", quality=q)
        out = "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    _cache[key] = out
    return out


def qr_svg(url):
    return qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1).to_string(encoding="unicode")


# ------------------------------------------------------------------ SVG figures
def map_svg():
    lon0, lon1, lat0, lat1 = 66.2, 71.4, 35.95, 39.45
    k, cosl = 150, math.cos(math.radians(37.7))
    W, H = (lon1 - lon0) * k * cosl, (lat1 - lat0) * k

    def P(lon, lat):
        return (lon - lon0) * k * cosl, (lat1 - lat) * k

    def path(pts):
        xy = [P(*p) for p in pts]
        d = f"M{xy[0][0]:.1f},{xy[0][1]:.1f}"
        for i in range(1, len(xy)):
            x0, y0 = xy[i - 1]
            x1, y1 = xy[i]
            d += f" Q{x0:.1f},{y0:.1f} {(x0 + x1) / 2:.1f},{(y0 + y1) / 2:.1f}"
        return d + f" T{xy[-1][0]:.1f},{xy[-1][1]:.1f}"

    panj = [(71.0, 38.75), (70.78, 38.42), (70.55, 38.1), (70.3, 37.85), (70.15, 37.6), (69.9, 37.55), (69.55, 37.25),
            (69.35, 37.15), (69.0, 37.25), (68.7, 37.1), (68.33, 37.05)]
    amu = [(68.33, 37.05), (68.0, 37.0), (67.7, 37.12), (67.28, 37.22), (66.9, 37.35), (66.5, 37.55), (66.2, 37.75)]
    vaxsh = [(69.9, 38.75), (69.35, 38.38), (69.1, 38.2), (68.9, 38.0), (68.78, 37.84), (68.65, 37.55), (68.5, 37.3), (68.33, 37.05)]
    kofar = [(69.05, 39.0), (68.95, 38.65), (68.85, 38.45), (68.6, 38.15), (68.45, 37.8), (68.3, 37.5), (68.15, 37.25), (68.05, 37.0)]
    surx = [(67.75, 38.85), (67.85, 38.45), (67.9, 38.27), (67.7, 37.95), (67.55, 37.6), (67.42, 37.3), (67.35, 37.2)]
    qunduz = [(68.75, 36.0), (68.85, 36.35), (68.86, 36.73), (68.75, 36.95), (68.6, 37.08)]
    eb = [(67.0, 39.3), (71.2, 39.3), (71.2, 38.6)] + panj[1:] + amu[1:5] + [(66.6, 37.6), (66.7, 38.3), (67.0, 39.3)]
    ebd = "M" + " L".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in eb) + "Z"
    towns = [("Ko'ktosh", 68.83, 38.40, 7, 12, "start", "home"), ("Dushanbe", 68.78, 38.56, 7, -5, "start", "city"),
             ("Hisor", 68.55, 38.53, -7, -5, "end", "t"), ("Boysun", 67.2, 38.21, 0, -9, "middle", "t"),
             ("Denov", 67.9, 38.27, -7, 4, "end", "t"), ("Sherobod", 67.0, 37.67, 0, -9, "middle", "t"),
             ("Termiz", 67.28, 37.22, 0, -9, "middle", "city"), ("Qo'rg'ontepa", 68.78, 37.84, 7, 3, "start", "t"),
             ("Ko'lob", 69.78, 37.91, 7, 3, "start", "t"), ("Baljuvon", 69.68, 38.31, 7, 3, "start", "t"),
             ("Garm", 70.3, 39.03, 7, 3, "start", "t"), ("Qal'ai Xumb", 70.79, 38.44, -8, 12, "end", "t"),
             ("Jilikul", 68.53, 37.49, -7, 3, "end", "t"), ("Chubek", 69.45, 37.22, 0, -8, "middle", "x"),
             ("Qunduz", 68.86, 36.73, -7, 3, "end", "t"), ("Xonobod", 69.12, 36.68, 6, -4, "start", "t"),
             ("Aliobod", 68.9, 36.55, -7, 8, "end", "t"), ("Toluqon", 69.53, 36.74, 6, 3, "start", "t"),
             ("Mozori Sharif", 67.11, 36.71, 0, 14, "middle", "city")]
    regions = [("Hisor", 68.3, 38.75), ("Baljuvon", 69.55, 38.55), ("Ko'lob", 70.05, 38.1), ("Qorategin", 70.4, 39.25),
               ("Darvoz", 70.95, 38.85), ("Qo'rg'ontepa", 68.95, 37.62), ("Surxon vohasi", 67.15, 37.9),
               ("Qatag'on", 69.6, 36.35), ("Afg'oniston", 67.6, 36.3)]
    rivers = [("Amudaryo", 67.62, 37.05, -8), ("Panj", 69.95, 37.47, 28), ("Vaxsh", 69.02, 38.07, 52),
              ("Kofarnihon", 68.34, 37.62, 66), ("Surxondaryo", 67.6, 37.75, 64)]
    s = [f'<svg class="map" viewBox="0 0 {W:.0f} {H:.0f}" xmlns="http://www.w3.org/2000/svg">',
         f'<defs><marker id="arr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="{M.MADDER}"/></marker>'
         '<pattern id="mtn" width="14" height="10" patternUnits="userSpaceOnUse"><path d="M1 9 L5 3 L9 9" fill="none" stroke="#B9A98A" stroke-width="1"/></pattern></defs>',
         f'<rect width="{W:.0f}" height="{H:.0f}" fill="#F7F3EA"/>', f'<path d="{ebd}" fill="#EADFC8"/>']
    for pts in ([(67.0, 39.12), (67.8, 39.05), (68.6, 39.1), (69.4, 39.12), (70.0, 39.2)], [(68.05, 38.35), (68.15, 37.95), (68.2, 37.6)],
                [(67.3, 38.6), (67.45, 38.3)]):
        s.append(f'<path d="{path(pts)}" fill="none" stroke="url(#mtn)" stroke-width="14" stroke-linecap="round"/>')
    for r in (panj, amu, vaxsh, kofar, surx, qunduz):
        s.append(f'<path d="{path(r)}" fill="none" stroke="#3F6EA5" stroke-width="{3 if r in (panj, amu) else 1.8}" stroke-linecap="round"/>')
    route = [(69.45, 37.22), (69.4, 37.6), (69.2, 37.95), (68.95, 38.05), (68.6, 37.95), (68.3, 37.85), (68.4, 38.05)]
    s.append(f'<path d="{path(route)}" fill="none" stroke="{M.MADDER}" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arr)"/>')
    for name, lon, lat, rot in rivers:
        x, y = P(lon, lat)
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" transform="rotate({rot} {x:.0f} {y:.0f})" class="riv">{uz(name)}</text>')
    for name, lon, lat in regions:
        x, y = P(lon, lat)
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" class="reg">{uz(name)}</text>')
    for name, lon, lat, dx, dy, anc, kind in towns:
        x, y = P(lon, lat)
        if kind == "home":
            s.append(M.medallion(round(x, 1), round(y, 1), 0.42))
        elif kind == "x":
            s.append(f'<path d="M{x-4:.1f},{y-4:.1f} L{x+4:.1f},{y+4:.1f} M{x+4:.1f},{y-4:.1f} L{x-4:.1f},{y+4:.1f}" stroke="{M.MADDER}" stroke-width="2.4"/>')
        else:
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 if kind == "city" else 3}" fill="{M.INK}" stroke="#fff" stroke-width="1"/>')
        s.append(f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" text-anchor="{anc}" class="town{" b" if kind in ("home", "city") else ""}">{uz(name)}</text>')
    x, y = P(68.25, 36.05)
    s.append(f'<text x="{x:.0f}" y="{y:.0f}" class="town i">{uz("↓ Kobul, Qal’ai Fotu (1926–1929)")}</text>')
    s.append(f'<g transform="translate(8,8)"><rect width="206" height="84" fill="#fff" fill-opacity=".94" stroke="#CDBF9F"/>'
             f'{M.medallion(14, 16, 0.42)}<text x="26" y="20" class="lg">Ibrohimbek tug\u2018ilgan joy</text>'
             '<rect x="6" y="30" width="16" height="10" fill="#EADFC8" stroke="#CDBF9F"/><text x="26" y="39" class="lg">Sharqiy Buxoro (taxminan)</text>'
             f'<path d="M6 54 H22" stroke="{M.MADDER}" stroke-width="2" stroke-dasharray="6 4"/><text x="26" y="58" class="lg">1931 yilgi yurish (sxematik)</text>'
             f'<path d="M10 68 L18 76 M18 68 L10 76" stroke="{M.MADDER}" stroke-width="2.4"/><text x="26" y="76" class="lg">Chubek kechuvi, 30.03.1931</text></g></svg>')
    return "".join(s)


def bars_svg(data, unit="", mx=None, W=640):
    """Single-series horizontal bars, direct labels, static print."""
    row, left, right = 40, 150, 230
    H = row * len(data) + 26
    mx = mx or max(v for _, v, _ in data) * 1.04
    sc = (W - left - right) / mx
    step = 10 ** int(math.log10(mx)) if mx > 0 else 1
    if mx / step < 3:
        step /= 2
    s = [f'<svg class="chart" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    t = 0
    while t <= mx:
        x = left + t * sc
        s.append(f'<line x1="{x:.1f}" y1="4" x2="{x:.1f}" y2="{H - 18}" stroke="#E6E0D4"/>'
                 f'<text x="{x:.1f}" y="{H - 4}" text-anchor="middle" class="ax">{int(t):,}</text>'.replace(",", " "))
        t += step
    for i, (lab, v, note) in enumerate(data):
        y = 6 + i * row
        w = max(v * sc, 6)
        s.append(f'<text x="{left - 10}" y="{y + 16}" text-anchor="end" class="cl">{uz(lab)}</text>')
        s.append(f'<path d="M{left},{y + 4} H{left + w - 4:.1f} Q{left + w:.1f},{y + 4} {left + w:.1f},{y + 8} V{y + 18} '
                 f'Q{left + w:.1f},{y + 22} {left + w - 4:.1f},{y + 22} H{left} Z" fill="{M.INDIGO}"/>')
        s.append(f'<text x="{left + w + 8:.1f}" y="{y + 17}" class="cv"><tspan class="n">{v:,}{unit}</tspan>'.replace(",", " ")
                 + f'<tspan class="nt" dx="8">{uz(note)}</tspan></text>')
    s.append(f'<line x1="{left}" y1="2" x2="{left}" y2="{H - 18}" stroke="{M.INK}" stroke-width="1.2"/></svg>')
    return "".join(s)


CHARTS = {
    "ogpu1931": lambda: bars_svg([("Taslim bo'lgan", 2648, "119 qo'rboshi + 2529 jangchi"),
                                  ("Halok bo'lgan", 1006, "19 qo'rboshi + 987 jangchi"),
                                  ("Asirga olingan", 185, "10 qo'rboshi + 175 jangchi")], mx=2900),
    "forces": lambda: bars_svg([("1921, kuz", 10000, "«10 mingdan ortiq» (Rajabov)"),
                                ("1922, yoz", 7000, "Boysundan chekingan kuch (Xatunog'li)"),
                                ("1923–24", 5000, "jangchilar (Ritter)"),
                                ("1925, sentyabr", 412, "23 qo'rboshi bilan (Xatunog'li)"),
                                ("1929", 3000, "Mozori Sharif jangi (Vikipediya)"),
                                ("1931, 1 may", 2500, "sovet hududida (Vikipediya)"),
                                ("1931, may oxiri", 900, "qurshovdan so'ng (Vikipediya)")], mx=10500),
}


# ------------------------------------------------------------------ blocks
def fig(imgs, cap, credit, mode=None):
    mode = mode or ("full" if len(imgs) > 1 else "side")
    cells = "".join(f'<img src="{uri(IMG / f)}" style="width:{w}%">' for f, w in imgs)
    capt = f'<figcaption>{uz(cap)}<span class="cr">{uz(credit)}</span></figcaption>'
    return f'<figure class="fig {mode}"><div class="imgs">{cells}</div>{capt}</figure>'


def card():
    rows = [("To'liq ismi", "Muhammad Ibrohimbek Chaqaboy o'g'li (Ibrohimbek Laqay, Ibrohimbek Chaqaboyev)"),
            ("Tug'ilgan", "1889, Ko'ktosh qishlog'i, Hisor bekligi, Buxoro amirligi"),
            ("Vafoti", "1932 yil 31 avgust, Toshkent (otib o'ldirilgan; ayrim manbalarda 1931)"),
            ("Kelib chiqishi", "o'zbek, laqay urug'ining eshonxo'ja bo'linmasi"),
            ("Otasi", "Chaqaboy to'qsabo (vaf. 1912)"),
            ("Unvonlari", "qorovulbegi, devonbegi, to'pchiboshi, «Islom lashkarboshisi»"),
            ("Laqablari", "«Laqaylik Robin Gud», «Sharq Napoleoni», «Laqaydan chiqqan Bonapart»"),
            ("Reabilitatsiya", "2021 yil 25 avgust, O'zbekiston Respublikasi Oliy sudi")]
    tr = "".join(f"<tr><th>{uz(a)}</th><td>{uz(b)}</td></tr>" for a, b in rows)
    return (f'<div class="card"><figure><img src="{uri(IMG / "ib_portrait.jpg")}">'
            f'<figcaption>{uz("Ibrohimbek. Surat sanasi noma’lum.")}<span class="cr">{uz("Wikimedia Commons («Ibragimbek.jpg»), manba: fergananews.com; jamoat mulki.")}</span></figcaption></figure>'
            f'<table>{tr}</table></div>')


def videos():
    out = []
    for code, vid, title, ch, note in C.VIDEOS:
        url = f"https://www.youtube.com/watch?v={vid}"
        out.append(f'<div class="vid"><div class="vq">{qr_svg(url)}</div><div class="vt"><span class="vc">{code}</span>'
                   f'<h4>{uz(title)}</h4><p class="ch">{uz(ch)}</p><p>{uz(note)}</p><p class="url">youtube.com/watch?v={vid}</p></div></div>')
    return "".join(out)


def is_archival(src):
    s = src.lower()
    return any(k in s for k in ("tergov", "maktub", "ish №", "telegramma", "hujjat"))


class Flow:
    """Renders blocks; tracks the last year shown in the margin."""

    def __init__(self):
        self.last = None
        self.h2n = 0
        self.anchor = ""
        self.sections = []

    def margin(self, text, note=None):
        ys = YEAR.findall(strip_tags(text))
        out = ""
        if ys and ys[0] != self.last:
            self.last = ys[0]
            out += f'<span class="yr">{ys[0]}</span>'
        if note:
            out += f'<span class="mn">{uz(note)}</span>'
        return out

    def block(self, b):
        t = b[0]
        if t == "h2":
            self.h2n += 1
            hid = f"{self.anchor}s{self.h2n}"
            self.sections.append((hid, b[1]))
            return f'<h2 id="{hid}">{uz(b[1])}</h2>'
        if t == "h3":
            return f"<h3>{uz(b[1])}</h3>"
        if t == "p":
            cls = " intro" if b[1].rstrip().endswith(":") else ""
            return f'<div class="row{cls}"><p>{uz(b[1])}</p><aside>{self.margin(b[1], b[2] if len(b) > 2 else None)}</aside></div>'
        if t == "list":
            return "".join(f'<div class="row li"><p>{uz(x)}</p><aside>{self.margin(x)}</aside></div>' for x in b[1])
        if t == "quote":
            if is_archival(b[2]):
                return (f'<div class="doc"><div class="dh">{uz(b[3] if len(b) > 3 else "Arxiv hujjatidan")}</div>'
                        f'<p>{uz(b[1])}</p><cite>{uz(b[2])}</cite></div>')
            return f'<blockquote><p>{uz(b[1])}</p><cite>{uz(b[2])}</cite></blockquote>'
        if t == "box":
            return f'<div class="box"><h5>{uz(b[1])}</h5><p>{uz(b[2])}</p></div>'
        if t == "fig":
            return fig(b[1], b[2], b[3], b[4] if len(b) > 4 else None)
        if t == "svg":
            svg = map_svg() if b[1] == "map" else CHARTS[b[1]]()
            return f'<figure class="fig full svgfig {b[1]}">{svg}<figcaption>{uz(b[2])}</figcaption></figure>'
        if t == "card":
            return card()
        if t == "videos":
            return videos()
        if t == "table":
            head = "".join(f"<th>{uz(h)}</th>" for h in b[1])
            rows = "".join("<tr>" + "".join(f"<td>{uz(c)}</td>" for c in r) + "</tr>" for r in b[2])
            return f'<div class="tbl"><p class="tcap">{uz(b[3])}</p><table><tr>{head}</tr>{rows}</table></div>'
        raise ValueError(t)


def footer(label):
    return f'<footer><span class="fl">{uz(label)}</span><span class="pno"></span></footer>'


def flow_section(anchor, blocks, rh, head_html="", fl=None):
    F = Flow()
    F.anchor = anchor
    body = "".join(F.block(b) for b in blocks)
    sec = (f'<section class="page flow" data-rh="{uz(rh)}"><div class="cols one"><div class="col">{head_html}{body}</div></div>'
           f'{footer(fl or rh)}</section>')
    return sec, F.sections


def chapter_pages(ch, part_title):
    blocks = ch["blocks"]
    F = Flow()
    F.anchor = ch["anchor"]
    body = "".join(F.block(b) for b in blocks)
    secs = "".join(f'<div class="osec"><span>{uz(t)}</span><i></i><b data-toc="{hid}"></b></div>' for hid, t in F.sections)
    opener = f'''<section class="page opener recto" id="{ch["anchor"]}">{M.band_svg()}
<div class="onum">{ch["num"]}</div>
<div class="ohead"><span class="opart">{uz(part_title)}</span><h1>{uz(ch["title"])}</h1>
<p class="odeck">{uz(ch["deck"])}</p><span class="oyears">{ch["years"]}</span></div>
<div class="osecs"><h6>Bobning tuzilishi</h6>{secs}</div>{footer(part_title)}</section>'''
    rh = f'{ch["num"]}-bob · {ch["title"]}'
    sec = (f'<section class="page flow" data-rh="{uz(rh)}"><div class="cols one"><div class="col">{body}</div></div>'
           f'{footer(part_title)}</section>')
    return opener + sec, F.sections


def part_page(p):
    return f'''<section class="page partp recto" id="part{p["num"]}">{M.field_svg(step=70)}
<div class="pin"><span class="pnum">{p["num"]}-qism</span><h1>{uz(p["title"])}</h1><p class="pdesc">{uz(p["desc"])}</p>
<blockquote class="pep"><p>{uz(p["epigraph"])}</p><cite>{uz(p["src"])}</cite></blockquote>
<div class="pch">{"".join(f'<div><b>{c["num"]}</b><span>{uz(c["title"])}</span></div>' for c in p["chapters"])}</div></div></section>'''


# ------------------------------------------------------------------ front & back matter
def cover():
    photo = uri(IMG / "ib_portrait.jpg", sepia=True)
    return f'''<section class="page cover">{M.field_svg(step=70)}
<div class="ctop"><span>{uz("Tarixiy-biografik kitob")}</span></div>
<div class="cmed">{M.cover_medallion(photo)}</div>
<div class="ctitle"><h1>{uz("Ibrohimbek qo'rboshi")}</h1><div class="years">{C.YEARS}</div><p>{uz(C.SUBTITLE)}</p></div>
<div class="cband">{M.band_svg()}</div>
<div class="cbot"><span>{uz("Toshkent, 2026")}</span></div></section>'''


def title_page():
    return f'''<section class="page plain tpage recto">
<div class="tp-mid"><p class="tk">{uz(C.KIND)}</p><h1>{uz(C.TITLE)}</h1><p class="ty">{C.YEARS}</p><p class="sub">{uz(C.SUBTITLE)}</p></div>
<div class="tp-orn">{M.band_svg(bg="#FFFFFF")}</div>
<div class="tp-bot">{uz("Toshkent — 2026")}</div></section>'''


def half_title():
    return f'''<section class="page plain htitle recto"><div class="ht"><h1>{uz(C.TITLE)}</h1><p>{C.YEARS}</p></div>
<div class="ht-orn">{M.band_svg(bg="#FFFFFF")}</div></section>'''


def frontispiece():
    return f'''<section class="page plain front"><figure><img src="{uri(IMG / "ib_portrait.jpg", sepia=True)}">
<figcaption>{uz("Muhammad Ibrohimbek Chaqaboy o'g'li (1889–1932)")}<span>{uz("Surat sanasi va muallifi noma'lum. Wikimedia Commons («Ibragimbek.jpg»); jamoat mulki.")}</span></figcaption></figure></section>'''


def notes_pages(n=2):
    lines = "".join("<i></i>" for _ in range(24))
    return "".join(f'<section class="page plain notes"><h4>{uz("Qaydlar uchun")}</h4><div class="nl">{lines}</div></section>' for _ in range(n))


def imprint_page():
    return f'''<section class="page plain imprint">
<div class="ab"><h5>Annotatsiya</h5><p>{uz(C.ABSTRACT)}</p>
<p><b>{uz("Kalit so'zlar:")}</b> {uz(C.KEYWORDS)}</p>
<p><b>{uz("Kimlar uchun:")}</b> {uz(C.AUDIENCE)}</p></div>
<div class="im">{"".join(f"<p>{uz(x)}</p>" for x in C.IMPRINT)}</div></section>'''


def toc_section(entries):
    rows = []
    for kind, a, t, extra in entries:
        if kind == "part":
            rows.append(f'<div class="trow tp"><span>{uz(t)}</span></div>')
        elif kind == "ch":
            rows.append(f'<div class="trow tc"><em>{extra}</em><span>{uz(t)}</span><i></i><b data-toc="{a}"></b></div>')
        elif kind == "sec":
            rows.append(f'<div class="trow ts"><span>{uz(t)}</span><i></i><b data-toc="{a}"></b></div>')
        else:
            rows.append(f'<div class="trow tm"><span>{uz(t)}</span><i></i><b data-toc="{a}"></b></div>')
    head = '<div class="mhead"><h1>Mundarija</h1></div>'
    return (f'<section class="page flow" data-rh="Mundarija"><div class="cols one"><div class="col">{head}'
            f'<div class="part toc">{"".join(rows)}</div></div></div>{footer("Mundarija")}</section>')


def mhead(anchor, title, lead=None):
    h = f'<div class="mhead" id="{anchor}"><h1>{uz(title)}</h1></div>'
    if lead:
        h += f'<p class="lead">{uz(lead)}</p>'
    return h


def appendices():
    out = []
    rh = "Ilovalar"

    def sec(anchor, title, body, cls, lead=None):
        return (f'<section class="page flow" data-rh="{uz(rh)} · {uz(title)}"><div class="cols one"><div class="col">{mhead(anchor, title, lead)}'
                f'<div class="part {cls}">{body}</div></div></div>{footer(rh)}</section>')

    chrono = "".join(f'<div class="crow"><b>{uz(d)}</b><span>{uz(e)}</span></div>' for d, e in C.CHRONO)
    dis = ('<div class="drow dh"><b>Masala</b><span>Birinchi variant</span><span>Ikkinchi variant</span></div>'
           + "".join(f'<div class="drow"><b>{uz(a)}</b><span>{uz(b)}</span><span>{uz(c)}</span></div>' for a, b, c in C.DISAGREE))
    per = "".join(f'<div class="prow"><b>{uz(a)}</b><span>{uz(b)}</span></div>' for a, b in C.PERSONS)
    glo = "".join(f'<div class="prow"><b>{uz(a)}</b><span>{uz(b)}</span></div>' for a, b in C.GLOSSARY)
    places = "".join(f'<div class="prow"><b>{uz(a)}</b><span>{uz(b)}</span></div>' for a, b in C.PLACES)
    qs = "".join(f'<div class="qrow qh"><b>{uz(ch)}</b></div>' + "".join(f'<div class="qrow"><b>{i}</b><span>{uz(q)}</span></div>' for i, q in enumerate(qq, 1))
                 for ch, qq in C.QUESTIONS)
    docs = "".join(f'<div class="doc"><div class="dh">{uz(t)}</div><p>{uz(x)}</p><cite>{uz(s)}</cite></div>' for t, x, s in C.DOCS)
    out += [sec("i1", "1-ilova. Xronologiya (1785–2021)", chrono, "chrono"),
            sec("i2", "2-ilova. Hujjat va guvohliklardan parchalar", docs, "docs",
                "Quyida kitobda tahlil qilingan hujjat, maktub va xotiralardan parchalar jamlandi. Har bir parcha qaysi nashr orqali olinganini ko'rsatadi."),
            sec("i3", "3-ilova. Manbalardagi farqlar", dis, "dis",
                "Turli manbalarda turlicha berilgan sana va ma'lumotlar. Har bir variantning muallifi qavs ichida ko'rsatilgan."),
            sec("i4", "4-ilova. Shaxslar ko'rsatkichi", per, "pers"),
            sec("i5", "5-ilova. Joy nomlari", places, "pers"),
            sec("i6", "6-ilova. Atamalar lug'ati", glo, "pers"),
            sec("i7", "7-ilova. Savol va topshiriqlar", qs, "qs",
                "Savollar boblar tartibida berilgan va dars, seminar hamda mustaqil ish uchun mo'ljallangan.")]
    refs = "".join(f'<div class="rrow"><b>{i}</b><span>{uz(r)}'
                   + (f'<em class="rn">{uz(C.REF_NOTES[i])}</em>' if i in C.REF_NOTES else '') + '</span></div>'
                   for i, r in enumerate(C.REFS, 1))
    vids = "".join(f'<div class="rrow"><b>{c}</b><span>{uz(t)}. — YouTube, «{uz(ch)}». https://www.youtube.com/watch?v={v}</span></div>'
                   for c, v, t, ch, n in C.VIDEOS)
    imgs = ('<div class="irow ih"><b>Rasm</b><span>Fayl</span><span>Muallif, manba</span><span>Litsenziya</span></div>'
            + "".join(f'<div class="irow"><b>{uz(a)}</b><span>{uz(b)}</span><span>{uz(c)}</span><span>{uz(d)}</span></div>' for a, b, c, d in C.IMAGES))
    out.append(f'<section class="page flow" data-rh="Adabiyotlar"><div class="cols one"><div class="col">{mhead("adab", "Foydalanilgan adabiyotlar", "Har bir manbadan keyin u nima ekanligi va kitobda qanday maqsadda ishlatilgani qisqacha izohlangan.")}'
               f'<h3>{uz("Ilmiy nashrlar, maqolalar va ensiklopediyalar")}</h3><div class="part refs">{refs}</div>'
               f'<h3>{uz("Videomanbalar")}</h3><div class="part refs">{vids}</div>'
               f'{mhead("rasm", "Rasmlar manbalari", "Kitobda faqat ochiq litsenziyali yoki jamoat mulki bo‘lgan tasvirlar ishlatildi. CC BY-SA 4.0 litsenziyali tasvirlar muallifi ko‘rsatilgan holda berildi.")}'
               f'<div class="part imgs">{imgs}</div></div></div>{footer("Adabiyotlar")}</section>')
    return "".join(out)


def back_page():
    return f'''<section class="page cover back">{M.field_svg(step=70)}
<div class="bk"><h2>{uz("Ibrohimbek qo'rboshi")}</h2><p class="by">{C.YEARS}</p>
{"".join(f"<p>{uz(x)}</p>" for x in C.BLURB)}
</div>
<div class="cband">{M.band_svg()}</div></section>'''


def main():
    css = (Path(__file__).parent / "kitob.css").read_text(encoding="utf-8")
    chapters = {}
    for f in sorted((Path(__file__).parent / "chapters").glob("c*.py")):
        mod = importlib.import_module(f"chapters.{f.stem}")
        chapters[mod.CH["anchor"]] = mod.CH
    toc = []
    body = []
    # preface + intro
    pre, s_pre = flow_section("sozboshi", C.PREFACE, "So'zboshi", mhead("sozboshi", "So'zboshi"))
    intro, s_in = flow_section("kirish", C.INTRO, "Kirish", mhead("kirish", "Kirish"))
    toc += [("m", "sozboshi", "So'zboshi", ""), ("m", "kirish", "Kirish", "")]
    toc += [("sec", h, t, "") for h, t in s_in]
    rec = lambda h: h.replace('<section class="page flow"', '<section class="page flow recto"', 1)
    body += [rec(pre), rec(intro)]
    for p in C.PARTS:
        chs = [chapters[a] for a in p["anchors"] if a in chapters]
        p = dict(p, chapters=chs)
        body.append(part_page(p))
        toc.append(("part", f"part{p['num']}", f"{p['num']}-qism. {p['title']}", ""))
        for ch in chs:
            html, secs = chapter_pages(ch, f"{p['num']}-qism · {p['title']}")
            body.append(html)
            toc.append(("ch", ch["anchor"], ch["title"], ch["num"]))
            toc += [("sec", h, t, "") for h, t in secs]
    concl, _ = flow_section("xulosa", C.CONCLUSION, "Xulosa", mhead("xulosa", "Xulosa"))
    body.append(rec(concl))
    toc.append(("m", "xulosa", "Xulosa", ""))
    toc += [("m", a, t, "") for a, t in C.APPX_TOC]
    body.append(rec(appendices()))
    pages = [cover(), half_title(), frontispiece(), title_page(), imprint_page(), rec(toc_section(toc))] + body + [notes_pages(), back_page()]
    fonts = ('<link href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,500;0,700;0,800;0,900;1,400;1,500;1,700'
             '&family=Alegreya+SC:wght@400;500;700&family=Alegreya+Sans:ital,wght@0,400;0,500;0,700;0,800;1,400&family=Courier+Prime:wght@400;700&display=swap" rel="stylesheet">')
    DIST.mkdir(exist_ok=True)
    (DIST / "mock.html").write_text(
        f'<!doctype html><html lang="uz"><head><meta charset="utf-8"><title>{uz(C.TITLE)} ({C.YEARS})</title>{fonts}'
        f'<style>{css}</style></head><body>{"".join(pages)}</body></html>', encoding="utf-8")
    print("dist/mock.html written;", len(chapters), "chapters")


if __name__ == "__main__":
    main()
