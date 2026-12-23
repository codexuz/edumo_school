# -*- coding: utf-8 -*-
"""Build dist/mock.html for the Ibrohimbek risola (A4, one column, paginated by render.js)."""
import base64
import math
import re
from io import BytesIO
from pathlib import Path

import qrcode
import qrcode.image.svg
from PIL import Image, ImageOps

import content as C

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
BRAND = ROOT / "assets" / "brand"
DIST = ROOT / "dist"
CHANNEL = "https://t.me/multilevel_express"


# ------------------------------------------------------------------ text helpers
def uz(t):
    t = re.sub(r"(?<=[oOgG])'", "\u2018", t)
    t = t.replace("'", "\u2019")
    t = re.sub(r"\[((?:V?\d+)(?:[–,-]\s?V?\d+)*)\]", r'<sup class="ref">[\1]</sup>', t)
    return t


def uri(path, mime=None, max_w=None, gray=False, q=86):
    p = Path(path)
    if max_w or gray:
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        if gray:
            im = ImageOps.grayscale(im).convert("RGB")
        if max_w and im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        b = BytesIO()
        im.save(b, "JPEG", quality=q)
        return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    mime = mime or ("image/png" if p.suffix == ".png" else "image/jpeg")
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def white_logo():
    im = Image.open(BRAND / "logo_blue.png").convert("RGBA")
    a = im.split()[3]
    w = Image.new("RGBA", im.size, (255, 255, 255, 0))
    w.putalpha(a)
    w = w.resize((im.width // 2, im.height // 2), Image.LANCZOS)
    b = BytesIO()
    w.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def qr_svg(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    return img.to_string(encoding="unicode")


# ------------------------------------------------------------------ SVG: map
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
        d += f" T{xy[-1][0]:.1f},{xy[-1][1]:.1f}"
        return d

    panj = [(71.0, 38.75), (70.78, 38.42), (70.55, 38.1), (70.3, 37.85), (70.15, 37.6), (69.9, 37.55), (69.55, 37.25),
            (69.35, 37.15), (69.0, 37.25), (68.7, 37.1), (68.33, 37.05)]
    amu = [(68.33, 37.05), (68.0, 37.0), (67.7, 37.12), (67.28, 37.22), (66.9, 37.35), (66.5, 37.55), (66.2, 37.75)]
    vaxsh = [(69.9, 38.75), (69.35, 38.38), (69.1, 38.2), (68.9, 38.0), (68.78, 37.84), (68.65, 37.55), (68.5, 37.3), (68.33, 37.05)]
    kofar = [(69.05, 39.0), (68.95, 38.65), (68.85, 38.45), (68.6, 38.15), (68.45, 37.8), (68.3, 37.5), (68.15, 37.25), (68.05, 37.0)]
    surx = [(67.75, 38.85), (67.85, 38.45), (67.9, 38.27), (67.7, 37.95), (67.55, 37.6), (67.42, 37.3), (67.35, 37.2)]
    qunduz = [(68.75, 36.0), (68.85, 36.35), (68.86, 36.73), (68.75, 36.95), (68.6, 37.08)]
    # Eastern Bukhara (schematic) area north of the river
    eb = [(67.0, 39.3), (71.2, 39.3), (71.2, 38.6), (70.78, 38.42), (70.55, 38.1), (70.3, 37.85), (70.15, 37.6), (69.9, 37.55),
          (69.55, 37.25), (69.35, 37.15), (69.0, 37.25), (68.7, 37.1), (68.33, 37.05), (68.0, 37.0), (67.7, 37.12),
          (67.28, 37.22), (66.9, 37.35), (66.6, 37.6), (66.7, 38.3), (67.0, 39.3)]
    ebd = "M" + " L".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in eb) + "Z"

    towns = [  # name, lon, lat, dx, dy, anchor, kind
        ("Ko'ktosh", 68.83, 38.40, 7, 12, "start", "home"),
        ("Dushanbe", 68.78, 38.56, 7, -5, "start", "city"),
        ("Hisor", 68.55, 38.53, -7, -5, "end", "t"),
        ("Boysun", 67.2, 38.21, 0, -9, "middle", "t"),
        ("Denov", 67.9, 38.27, -7, 4, "end", "t"),
        ("Sherobod", 67.0, 37.67, 0, -9, "middle", "t"),
        ("Termiz", 67.28, 37.22, 0, -9, "middle", "city"),
        ("Qo'rg'ontepa", 68.78, 37.84, 7, 3, "start", "t"),
        ("Ko'lob", 69.78, 37.91, 7, 3, "start", "t"),
        ("Baljuvon", 69.68, 38.31, 7, 3, "start", "t"),
        ("Garm", 70.3, 39.03, 7, 3, "start", "t"),
        ("Qal'ai Xumb", 70.79, 38.44, -8, 12, "end", "t"),
        ("Jilikul", 68.53, 37.49, -7, 3, "end", "t"),
        ("Chubek", 69.45, 37.22, 0, -8, "middle", "x"),
        ("Qunduz", 68.86, 36.73, -7, 3, "end", "t"),
        ("Xonobod", 69.12, 36.68, 6, -4, "start", "t"),
        ("Aliobod", 68.9, 36.55, -7, 8, "end", "t"),
        ("Toluqon", 69.53, 36.74, 6, 3, "start", "t"),
        ("Mozori Sharif", 67.11, 36.71, 0, 14, "middle", "city"),
    ]
    regions = [("HISOR", 68.3, 38.75), ("BALJUVON", 69.55, 38.55), ("KO'LOB", 70.05, 38.1), ("QORATEGIN", 70.4, 39.25),
               ("DARVOZ", 70.95, 38.85), ("QO'RG'ONTEPA", 68.95, 37.62), ("SURXON VOHASI", 67.15, 37.9),
               ("QATAG'ON", 69.6, 36.35), ("AFG'ONISTON", 67.6, 36.3)]
    rivers = [("Amudaryo", 67.62, 37.05, -8), ("Panj", 69.95, 37.47, 28), ("Vaxsh", 69.02, 38.07, 52),
              ("Kofarnihon", 68.34, 37.62, 66), ("Surxondaryo", 67.6, 37.75, 64)]
    s = [f'<svg class="map" viewBox="0 0 {W:.0f} {H:.0f}" xmlns="http://www.w3.org/2000/svg">',
         '<defs><pattern id="mtn" width="14" height="10" patternUnits="userSpaceOnUse"><path d="M1 9 L5 3 L9 9" fill="none" stroke="#B9A98A" stroke-width="1"/></pattern></defs>',
         f'<rect width="{W:.0f}" height="{H:.0f}" fill="#F4EFE4"/>',
         f'<path d="{ebd}" fill="#E8DCC3" stroke="none"/>']
    # mountain ridges (schematic bands)
    for pts in ([(67.0, 39.12), (67.8, 39.05), (68.6, 39.1), (69.4, 39.12), (70.0, 39.2)],
                [(68.05, 38.35), (68.15, 37.95), (68.2, 37.6)],
                [(67.3, 38.6), (67.45, 38.3)]):
        s.append(f'<path d="{path(pts)}" fill="none" stroke="url(#mtn)" stroke-width="14" stroke-linecap="round"/>')
    for r in (panj, amu, vaxsh, kofar, surx, qunduz):
        s.append(f'<path d="{path(r)}" fill="none" stroke="#4E7FB8" stroke-width="{3 if r in (panj, amu) else 1.8}" stroke-linecap="round"/>')
    # 1931 route (schematic)
    route = [(69.45, 37.22), (69.4, 37.6), (69.2, 37.95), (68.95, 38.05), (68.6, 37.95), (68.3, 37.85), (68.4, 38.05)]
    s.append(f'<path d="{path(route)}" fill="none" stroke="#B3261E" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arr)"/>')
    s.insert(1, '<defs><marker id="arr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#B3261E"/></marker></defs>')
    for name, lon, lat, rot in rivers:
        x, y = P(lon, lat)
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" transform="rotate({rot} {x:.0f} {y:.0f})" class="riv">{uz(name)}</text>')
    for name, lon, lat in regions:
        x, y = P(lon, lat)
        s.append(f'<text x="{x:.0f}" y="{y:.0f}" class="reg">{uz(name)}</text>')
    for name, lon, lat, dx, dy, anc, kind in towns:
        x, y = P(lon, lat)
        if kind == "home":
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#B8892E" stroke="#fff" stroke-width="1.5"/>')
        elif kind == "x":
            s.append(f'<path d="M{x-4:.1f},{y-4:.1f} L{x+4:.1f},{y+4:.1f} M{x+4:.1f},{y-4:.1f} L{x-4:.1f},{y+4:.1f}" stroke="#B3261E" stroke-width="2.4"/>')
        else:
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 if kind == "city" else 3}" fill="#14213D" stroke="#fff" stroke-width="1"/>')
        cls = "town b" if kind in ("home", "city") else "town"
        s.append(f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" text-anchor="{anc}" class="{cls}">{uz(name)}</text>')
    # Kabul pointer
    x, y = P(68.25, 36.05)
    s.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="start" class="town i">↓ Kobul, Qal{uz("\'")}ai Fotu (1926–1929)</text>')
    # legend
    lx, ly = 8, 8
    s.append(f'<g transform="translate({lx:.0f},{ly:.0f})"><rect width="206" height="84" rx="6" fill="#fff" fill-opacity=".92" stroke="#C9B98F"/>'
             '<circle cx="14" cy="16" r="6" fill="#B8892E"/><text x="26" y="20" class="lg">Ibrohimbek tug\u2018ilgan joy</text>'
             '<rect x="6" y="30" width="16" height="10" fill="#E8DCC3" stroke="#C9B98F"/><text x="26" y="39" class="lg">Sharqiy Buxoro (taxminan)</text>'
             '<path d="M6 54 H22" stroke="#B3261E" stroke-width="2" stroke-dasharray="6 4"/><text x="26" y="58" class="lg">1931 yilgi yurish (sxematik)</text>'
             '<path d="M10 68 L18 76 M18 68 L10 76" stroke="#B3261E" stroke-width="2.4"/><text x="26" y="76" class="lg">Chubek kechuvi, 30.03.1931</text></g>')
    s.append("</svg>")
    return "".join(s)


# ------------------------------------------------------------------ SVG: chart (single series, static)
def chart_svg():
    data = [("Taslim bo'lgan", 2648, "119 qo'rboshi + 2529 jangchi"),
            ("Halok bo'lgan", 1006, "19 qo'rboshi + 987 jangchi"),
            ("Asirga olingan", 185, "10 qo'rboshi + 175 jangchi")]
    W, row, left, right = 620, 44, 120, 210
    H = row * len(data) + 26
    mx = 2700
    sc = (W - left - right) / mx
    s = [f'<svg class="chart" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for t in (0, 1000, 2000):
        x = left + t * sc
        s.append(f'<line x1="{x:.1f}" y1="6" x2="{x:.1f}" y2="{H - 18}" stroke="#E4DED2" stroke-width="1"/>'
                 f'<text x="{x:.1f}" y="{H - 4}" text-anchor="middle" class="ax">{t:,}'.replace(",", " ") + "</text>")
    for i, (lab, v, note) in enumerate(data):
        y = 8 + i * row
        w = v * sc
        r = 4
        s.append(f'<text x="{left - 10}" y="{y + 17}" text-anchor="end" class="cl">{uz(lab)}</text>')
        s.append(f'<path d="M{left},{y + 4} H{left + w - r:.1f} Q{left + w:.1f},{y + 4} {left + w:.1f},{y + 4 + r} '
                 f'V{y + 22 - r} Q{left + w:.1f},{y + 22} {left + w - r:.1f},{y + 22} H{left} Z" fill="#14213D"/>')
        s.append(f'<text x="{left + w + 8:.1f}" y="{y + 18}" class="cv"><tspan class="n">{v:,}'.replace(",", " ")
                 + f'</tspan>  <tspan class="nt">{uz(note)}</tspan></text>')
    s.append(f'<line x1="{left}" y1="4" x2="{left}" y2="{H - 18}" stroke="#14213D" stroke-width="1.2"/></svg>')
    return "".join(s)


# ------------------------------------------------------------------ blocks
def fig(imgs, cap, credit):
    cells = "".join(f'<img src="{uri(IMG / f, max_w=1400)}" style="width:{w}%">' for f, w in imgs)
    return (f'<figure class="fig"><div class="imgs">{cells}</div>'
            f'<figcaption>{uz(cap)}<span class="cr">{uz(credit)}</span></figcaption></figure>')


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
            f'<figcaption>{uz("4-rasm. Ibrohimbek. Surat sanasi noma'lum.")}<span class="cr">{uz("Wikimedia Commons («Ibragimbek.jpg»), manba: fergananews.com; jamoat mulki.")}</span></figcaption></figure>'
            f'<table>{tr}</table></div>')


def videos():
    out = []
    vs = C.VIDEOS
    for i in range(0, len(vs), 2):
        cells = []
        for code, vid, title, ch, note in vs[i:i + 2]:
            url = f"https://www.youtube.com/watch?v={vid}"
            cells.append(f'<div class="vid"><div class="vq">{qr_svg(url)}</div><div><b class="vc">{code}</b>'
                         f'<h4>{uz(title)}</h4><p class="ch">▶ {uz(ch)}</p><p>{uz(note)}</p>'
                         f'<p class="url">youtu.be/{vid}</p></div></div>')
        out.append(f'<div class="vrow">{"".join(cells)}</div>')
    return "".join(out)


def block(b):
    t = b[0]
    if t == "h2":
        return f"<h2>{uz(b[1])}</h2>"
    if t == "h3":
        return f"<h3>{uz(b[1])}</h3>"
    if t == "p":
        cls = ' class="intro"' if b[1].rstrip().endswith(":") else ""
        return f"<p{cls}>{uz(b[1])}</p>"
    if t == "list":
        return "".join(f'<p class="li">{uz(x)}</p>' for x in b[1])
    if t == "quote":
        return f'<blockquote><p>«{uz(b[1])}»</p><cite>— {uz(b[2])}</cite></blockquote>'
    if t == "box":
        return f'<div class="box"><h5>{uz(b[1])}</h5><p>{uz(b[2])}</p></div>'
    if t == "fig":
        return fig(b[1], b[2], b[3])
    if t == "svg":
        svg = map_svg() if b[1] == "map" else chart_svg()
        return f'<figure class="fig svgfig {b[1]}">{svg}<figcaption>{uz(b[2])}</figcaption></figure>'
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
    return f'<footer><span>{uz(label)}</span><span class="pno"></span></footer>'


def flow(anchor, kicker, title, blocks, label, lead=None):
    head = (f'<div class="chead" id="{anchor}"><span class="kick">{uz(kicker)}</span><h1>{uz(title)}</h1>'
            f'<i class="orn"></i></div>')
    if lead:
        head += f'<p class="lead">{uz(lead)}</p>'
    body = "".join(block(b) for b in blocks)
    return (f'<section class="page flow"><div class="cols one"><div class="col">{head}{body}</div></div>'
            f'{footer(label)}</section>')


# ------------------------------------------------------------------ pages
def cover(logo):
    photo = uri(IMG / "ib_custody.jpg", gray=True)
    return f'''<section class="page cover">
<div class="cgirih"></div>
<div class="ctop"><img class="clogo" src="{logo}"><span>{uz(C.KIND.upper())}</span></div>
<div class="arch"><img src="{photo}"></div>
<div class="ctitle"><h1>{uz("IBROHIMBEK<br>QO'RBOSHI")}</h1><div class="years"><i></i>{C.YEARS}<i></i></div>
<p>{uz(C.SUBTITLE)}</p></div>
<div class="cbot"><span>{uz("Faktlar · Hujjatlar · Fotosuratlar · Videomanbalar")}</span><b>{uz("Toshkent · 2026")}</b></div>
</section>'''


def title_page():
    return f'''<section class="page plain tpage">
<div class="tp-top"><img src="{uri(BRAND / "logo_blue.png")}"><span>{uz("Impulse o'quv markazi · Tarix kutubxonasi")}</span></div>
<div class="tp-mid"><span class="kick">{uz(C.KIND)}</span><h1>{uz(C.TITLE)}</h1><h2>{C.YEARS}</h2><p class="sub">{uz(C.SUBTITLE)}</p></div>
<div class="tp-abs"><h5>Annotatsiya</h5><p>{uz(C.ABSTRACT)}</p>
<p class="kw"><b>{uz("Kalit so'zlar:")}</b> {uz(C.KEYWORDS)}</p>
<p class="aud"><b>{uz("Kimlar uchun:")}</b> {uz("tarix fani o'qituvchilari, talabalar, yuqori sinf o'quvchilari va O'zbekiston tarixiga qiziquvchi keng kitobxonlar.")}</p></div>
<div class="tp-bot">{uz("Risola ochiq manbalardagi ilmiy nashrlar, arxivga asoslangan tadqiqotlar, ommaviy axborot vositalari va videomateriallar asosida tayyorlandi. Har bir muhim fakt uchun kvadrat qavsda adabiyotlar ro'yxatidagi raqam ko'rsatilgan.")}<br>© 2026 Impulse o'quv markazi</div>
</section>'''


TOC = [("kirish", "Kirish"), ("b1", "I bob. Tarixiy fon: Sharqiy Buxoro va laqaylar"),
       ("b2", "II bob. Kelib chiqishi va shakllanishi"), ("b3", "III bob. Kurash yillari (1921–1926)"),
       ("b4", "IV bob. Afg'oniston davri (1926–1931)"), ("b5", "V bob. 1931 yil: so'nggi yurish, asirlik va qatl"),
       ("b6", "VI bob. Tarixshunoslik va baholar"), ("b7", "VII bob. Xotira: adabiyot, san'at va videomanbalar"),
       ("xulosa", "Xulosa"), ("i1", "1-ilova. Xronologik jadval"), ("i2", "2-ilova. Manbalardagi farqlar"),
       ("i3", "3-ilova. Shaxslar ko'rsatkichi"), ("i4", "4-ilova. Atamalar lug'ati"),
       ("i5", "5-ilova. Savol va topshiriqlar"), ("adab", "Foydalanilgan adabiyotlar"), ("rasm", "Rasmlar manbalari")]


def toc_page():
    rows = "".join(f'<a class="trow{" sub" if a[0] == "i" else ""}"><span>{uz(t)}</span><i></i><b data-toc="{a}"></b></a>' for a, t in TOC)
    return f'''<section class="page plain tocp"><div class="chead"><span class="kick">Mundarija</span><h1>Mundarija</h1><i class="orn"></i></div>
<div class="toc">{rows}</div>{footer("Ibrohimbek qo'rboshi (1889–1932)")}</section>'''


def appendices():
    chrono = "".join(f'<div class="crow"><b>{uz(d)}</b><span>{uz(e)}</span></div>' for d, e in C.CHRONO)
    dis = ('<div class="drow dh"><b>Masala</b><span>1-variant</span><span>2-variant</span></div>'
           + "".join(f'<div class="drow"><b>{uz(a)}</b><span>{uz(b)}</span><span>{uz(c)}</span></div>' for a, b, c in C.DISAGREE))
    per = "".join(f'<div class="prow"><b>{uz(a)}</b><span>{uz(b)}</span></div>' for a, b in C.PERSONS)
    glo = "".join(f'<div class="prow"><b>{uz(a)}</b><span>{uz(b)}</span></div>' for a, b in C.GLOSSARY)
    qs = "".join(f'<div class="qrow"><b>{i}</b><span>{uz(q)}</span></div>' for i, q in enumerate(C.QUESTIONS, 1))
    refs = "".join(f'<div class="rrow"><b>[{i}]</b><span>{uz(r) if i < 11 or i > 14 else r}</span></div>' for i, r in enumerate(C.REFS, 1))
    vids = "".join(f'<div class="rrow"><b>[{c}]</b><span>{t}. — YouTube, «{ch}». https://www.youtube.com/watch?v={v}</span></div>'
                   for c, v, t, ch, n in C.VIDEOS)
    imgs = ('<div class="irow ih"><b>Rasm</b><span>Fayl</span><span>Muallif / manba</span><span>Litsenziya</span></div>'
            + "".join(f'<div class="irow"><b>{uz(a)}</b><span>{uz(b)}</span><span>{uz(c)}</span><span>{uz(d)}</span></div>' for a, b, c, d in C.IMAGES))
    lab = "Ilovalar"

    def sec(anchor, kicker, title, body, cls, lead=None):
        head = f'<div class="chead" id="{anchor}"><span class="kick">{uz(kicker)}</span><h1>{uz(title)}</h1><i class="orn"></i></div>'
        if lead:
            head += f'<p class="lead">{uz(lead)}</p>'
        return (f'<section class="page flow"><div class="cols one"><div class="col">{head}<div class="part {cls}">{body}</div></div></div>'
                f'{footer(lab)}</section>')

    return "".join([
        sec("i1", "1-ilova", "Xronologik jadval", chrono, "chrono"),
        sec("i2", "2-ilova", "Manbalardagi farqlar", dis, "dis",
            "Quyidagi jadvalda turli manbalarda turlicha berilgan sana va ma'lumotlar jamlandi. Har bir variantning muallifi qavs ichida ko'rsatilgan."),
        sec("i3", "3-ilova", "Shaxslar ko'rsatkichi", per, "pers"),
        sec("i4", "4-ilova", "Atamalar lug'ati", glo, "pers"),
        sec("i5", "5-ilova", "Savol va topshiriqlar", qs, "qs",
            "Savollar dars, seminar va mustaqil ish uchun mo'ljallangan. Javob berishda risoladagi manbalarga havola qiling."),
        (f'<section class="page flow"><div class="cols one"><div class="col">'
         f'<div class="chead" id="adab"><span class="kick">Bibliografiya</span><h1>Foydalanilgan adabiyotlar</h1><i class="orn"></i></div>'
         f'<h3>{uz("Ilmiy nashrlar, maqolalar va ensiklopediyalar")}</h3><div class="part refs">{refs}</div>'
         f'<h3>{uz("Videomanbalar (YouTube)")}</h3><div class="part refs">{vids}</div>'
         f'<div class="chead sm" id="rasm"><span class="kick">Illyustratsiyalar</span><h1>Rasmlar manbalari</h1><i class="orn"></i></div>'
         f'<p class="lead">{uz("Risolada faqat ochiq litsenziyali yoki jamoat mulki bo‘lgan tasvirlardan foydalanildi. CC BY-SA 4.0 litsenziyali tasvirlar muallif ko‘rsatilgan holda, o‘zgartirishsiz berildi.")}</p>'
         f'<div class="part imgs">{imgs}</div></div></div>{footer(lab)}</section>'),
    ])


def back_page(logo):
    return f'''<section class="page cover back">
<div class="cgirih"></div>
<div class="bk"><img class="clogo" src="{logo}">
<h2>{uz("Ibrohimbek qo'rboshi (1889–1932)")}</h2>
<p>{uz("Laqay urug'idan chiqqan bu lashkarboshi o'n yildan ortiq Sharqiy Buxoro tog'larida va Shimoliy Afg'onistonda kurash olib bordi. Sovet davrida «bosmachi» deb qoralangan, 2021 yilda esa O'zbekiston Oliy sudi tomonidan oqlangan Ibrohimbekning hayoti — XX asr O'rta Osiyo tarixining eng murakkab sahifalaridan biri.")}</p>
<p>{uz("Risolada o'zbek, rus, ingliz va turk tillaridagi 20 dan ortiq ilmiy manba, arxiv suratlari, xarita, xronologiya, manbalardagi farqlar jadvali va YouTube'dagi videomanbalar jamlangan.")}</p>
<div class="bq"><div class="q">{qr_svg(CHANNEL)}</div><span>{uz("Yangi kitob va qo'llanmalar uchun<br>Telegram kanalimiz:")}<br><b>t.me/multilevel_express</b></span></div>
</div></section>'''


def main():
    css = (Path(__file__).parent / "risola.css").read_text(encoding="utf-8")
    logo = white_logo()
    L = "Ibrohimbek qo'rboshi (1889–1932)"
    pages = [cover(logo), title_page(), toc_page(),
             flow("kirish", "Kirish", "Kirish", C.INTRO, L),
             flow("b1", "I bob", "Tarixiy fon: Sharqiy Buxoro va laqaylar", C.CH1, "I bob · Tarixiy fon"),
             flow("b2", "II bob", "Kelib chiqishi va shakllanishi", C.CH2, "II bob · Kelib chiqishi"),
             flow("b3", "III bob", "Kurash yillari (1921–1926)", C.CH3, "III bob · Kurash yillari"),
             flow("b4", "IV bob", "Afg'oniston davri (1926–1931)", C.CH4, "IV bob · Afg'oniston davri"),
             flow("b5", "V bob", "1931 yil: so'nggi yurish, asirlik va qatl", C.CH5, "V bob · 1931 yil"),
             flow("b6", "VI bob", "Tarixshunoslik va baholar", C.CH6, "VI bob · Tarixshunoslik"),
             flow("b7", "VII bob", "Xotira: adabiyot, san'at va videomanbalar", C.CH7, "VII bob · Xotira"),
             flow("xulosa", "Yakun", "Xulosa", C.CONCLUSION, "Xulosa"),
             appendices(), back_page(logo)]
    fonts = ('<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:ital,wght@0,400;0,600;0,700;1,400;1,600'
             '&family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">')
    DIST.mkdir(exist_ok=True)
    (DIST / "mock.html").write_text(
        f'<!doctype html><html lang="uz"><head><meta charset="utf-8"><title>{uz(C.TITLE)} ({C.YEARS})</title>{fonts}'
        f'<style>{css}</style></head><body>{"".join(pages)}</body></html>', encoding="utf-8")
    print("dist/mock.html written")


if __name__ == "__main__":
    main()
