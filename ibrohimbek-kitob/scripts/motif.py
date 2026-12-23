# -*- coding: utf-8 -*-
"""Laqay kashtasi motivlari (SVG): quyosh-doira (oy), qo'chqor shoxi ilmoqlari, tumor uchburchaklari.

Palette (Lakai embroidery): ro'yan qizili (madder), indigo, oxra, qora siyoh, xom paxta.
"""
MADDER = "#7E2219"
INDIGO = "#22305B"
OCHRE = "#B9832F"
INK = "#1E1C1A"
COTTON = "#F1E6CF"


def _horn(stroke, sw):
    return (f'<path d="M11 -11 C20 -20 31 -15 27 -6 C24 0 16 -1 18 -8" fill="none" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="round"/>')


def medallion(cx, cy, s=1.0, fill=OCHRE, core=INK, horn=COTTON, dot=COTTON, sw=2.6):
    horns = "".join(f'<g transform="rotate({a})">{_horn(horn, sw)}</g>' for a in (0, 90, 180, 270))
    dots = "".join(f'<circle cx="{12.5:.1f}" cy="0" r="1.5" fill="{dot}" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return (f'<g transform="translate({cx} {cy}) scale({s})"><circle r="15" fill="{fill}"/><circle r="10" fill="{core}"/>'
            f'{dots}<circle r="3.8" fill="{dot}"/>{horns}</g>')


def amulet(cx, cy, s=1.0, fill=INK, stroke=OCHRE):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M0 -7 L7 0 L0 7 L-7 0Z" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="1.4"/><circle r="1.6" fill="{stroke}"/></g>')


def band_svg(width_mm=210, height_mm=15, bg=MADDER, tile=80):
    """Full-bleed horizontal embroidery band."""
    h = tile * 0.72
    n = int(width_mm / height_mm * h / tile) + 2
    w = n * tile
    parts = [f'<svg class="kband" viewBox="0 0 {w} {h:.0f}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">',
             f'<rect width="{w}" height="{h:.0f}" fill="{bg}"/>',
             f'<path d="M0 3 H{w} M0 {h - 3:.0f} H{w}" stroke="{OCHRE}" stroke-width="1.6" stroke-dasharray="6 4"/>']
    for i in range(n):
        x = i * tile + tile / 2
        parts.append(medallion(x, h / 2, 0.9))
        parts.append(amulet(i * tile, h / 2, 0.9))
    parts.append("</svg>")
    return "".join(parts)


def cover_medallion(photo_uri, size=300):
    """Large sun-disc medallion holding a circular photograph."""
    c = size / 2
    r_photo = size * 0.30
    hooks = []
    for k in range(16):
        a = k * 22.5
        hooks.append(f'<g transform="rotate({a} {c} {c}) translate({c} {c - r_photo - 22}) scale(1.25)">'
                     f'<path d="M0 6 C0 -6 10 -12 14 -5 C17 0 11 4 8 0" fill="none" stroke="{COTTON}" stroke-width="2.4" '
                     f'stroke-linecap="round"/></g>')
    dots = "".join(f'<circle cx="{c}" cy="{c - r_photo - 9}" r="2.6" fill="{INK}" transform="rotate({k * 11.25} {c} {c})"/>'
                   for k in range(32))
    tri = "".join(f'<path d="M{c} {c - r_photo - 52} l7 12 h-14z" fill="{OCHRE}" transform="rotate({k * 22.5 + 11.25} {c} {c})"/>'
                  for k in range(16))
    return (f'<svg class="medal" viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><clipPath id="ph"><circle cx="{c}" cy="{c}" r="{r_photo}"/></clipPath></defs>'
            f'{tri}<circle cx="{c}" cy="{c}" r="{r_photo + 16}" fill="{OCHRE}"/>{dots}'
            f'<circle cx="{c}" cy="{c}" r="{r_photo + 4}" fill="{INK}"/>'
            f'<image href="{photo_uri}" x="{c - r_photo}" y="{c - r_photo}" width="{2 * r_photo}" height="{2 * r_photo}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#ph)"/>{"".join(hooks)}</svg>')


def field_svg(w=210, h=297, bg=MADDER, step=46):
    """Faint all-over pattern for part dividers and covers."""
    parts = [f'<svg class="kfield" viewBox="0 0 {w * 4} {h * 4}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">',
             f'<rect width="{w * 4}" height="{h * 4}" fill="{bg}"/><g opacity=".16">']
    for j in range(0, h * 4 + step, step * 2):
        for i in range(0, w * 4 + step, step * 2):
            parts.append(medallion(i, j, 1.0, fill=COTTON, core=bg, horn=COTTON, dot=bg))
            parts.append(amulet(i + step, j + step, 1.0, fill=bg, stroke=COTTON))
    parts.append("</g></svg>")
    return "".join(parts)
