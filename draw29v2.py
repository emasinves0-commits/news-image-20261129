#!/usr/bin/env python3
"""draw29v2.py — renders entry.png for news-image-20261129 v2.

Fresh layout for the 48-story / 11-region revision (NOT a re-type of v1's
draw29.py): masthead + region strip + ticker + 3 illustrated leads + numbers
band + THE DAY IN TEN + ALSO (35 one-liners) + world map with pins + DATE
CHECK + footer. Deterministic: no timestamps, no randomness. 1024x1024.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories29v2 import (
    ALSO, CONTINENTS, DATECHECK_BODY, DATECHECK_TITLE, DATELINE, FOOTER,
    LEADS, MASTHEAD, NUMBERS, PINS, REGIONS, SUBLINE, TAG_STYLE, TEN,
    TICKER, F_BOLD, F_COND, F_CONDB, F_CONDEB, F_REG, F_SERIF, F_SERIF_BLACK,
    F_SERIF_BOLD, GREY, INK, LAND, LAND_EDGE, LINE, NAVY, PAPER, PAPER2, RED,
    SEA, SKY, WARNINGS, fit_text, font, warn, wrap,
)

W, H = 1024, 1024
MX = 24                      # side margin
CW = W - 2 * MX              # content width = 976


def draw_tag(d, x_right, y, tag, size=9):
    """Provenance chip right-aligned at x_right, top y. Returns left x."""
    f = font(F_CONDB, size)
    tw = d.textlength(tag, font=f)
    w = tw + 10
    h = size + 6
    x0 = x_right - w
    fill, text, edge = TAG_STYLE[tag]
    d.rectangle([x0, y, x0 + w, y + h], fill=fill,
                outline=edge if edge else fill, width=1)
    d.text((x0 + 5, y + 3), tag, font=f, fill=text)
    return x0


def rule(d, x0, x1, y, fill=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def section_head(d, x, y, text, size=14):
    """Section header: red number-free small caps + thin rule below."""
    f = font(F_CONDEB, size)
    d.text((x, y), text, font=f, fill=INK)
    tw = d.textlength(text, font=f)
    rule(d, x + tw + 10, x + CW, y + size // 2, fill=LINE, width=1)
    return y + size + 6


# ---------------------------------------------------------------- icons
def icon_drone(d, x, y, s=26):
    c = (x + s / 2, y + s / 2)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        d.line([c, (x + s / 2 + dx * s * 0.42, y + s / 2 + dy * s * 0.42)],
               fill=INK, width=2)
        d.ellipse([x + s / 2 + dx * s * 0.42 - 3, y + s / 2 + dy * s * 0.42 - 3,
                   x + s / 2 + dx * s * 0.42 + 3, y + s / 2 + dy * s * 0.42 + 3],
                  outline=INK, width=2)
    d.rectangle([c[0] - 5, c[1] - 3, c[0] + 5, c[1] + 3], fill=RED)


def icon_burst(d, x, y, s=26):
    c = (x + s / 2, y + s / 2)
    for k in range(8):
        import math
        a = k * math.pi / 4
        d.line([c, (c[0] + math.cos(a) * s * 0.48,
                    c[1] + math.sin(a) * s * 0.48)], fill=RED, width=2)
    d.ellipse([c[0] - 4, c[1] - 4, c[0] + 4, c[1] + 4], fill=INK)


def icon_school(d, x, y, s=26):
    d.polygon([(x + 1, y + 11), (x + s / 2, y + 1), (x + s - 1, y + 11)],
              fill=RED)
    d.rectangle([x + 4, y + 11, x + s - 4, y + s - 1], fill=NAVY)
    d.rectangle([x + s / 2 - 3, y + 17, x + s / 2 + 3, y + s - 1],
                fill=PAPER2)
    d.rectangle([x + 7, y + 14, x + 11, y + 18], fill=PAPER2)
    d.rectangle([x + s - 11, y + 14, x + s - 7, y + 18], fill=PAPER2)


def icon_cross(d, x, y, s=26):
    c = (x + s / 2, y + s / 2)
    d.ellipse([x + 1, y + 1, x + s - 1, y + s - 1], outline=RED, width=2)
    d.rectangle([c[0] - 2, c[1] - 7, c[0] + 2, c[1] + 7], fill=RED)
    d.rectangle([c[0] - 7, c[1] - 2, c[0] + 7, c[1] + 2], fill=RED)


def icon_podium(d, x, y, s=26):
    d.polygon([(x + 4, y + s - 1), (x + 8, y + 12), (x + s - 8, y + 12),
               (x + s - 4, y + s - 1)], fill=NAVY)
    d.line([(x + s / 2, y + 12), (x + s / 2, y + 4)], fill=INK, width=2)
    d.ellipse([x + s / 2 - 3, y + 1, x + s / 2 + 3, y + 7], fill=INK)


def icon_ship(d, x, y, s=26):
    d.rectangle([x + 5, y + 6, x + s - 6, y + 14], fill=NAVY)
    d.rectangle([x + 8, y + 8, x + 12, y + 12], fill=RED)
    d.rectangle([x + 14, y + 8, x + 18, y + 12], fill=PAPER2)
    d.polygon([(x + 2, y + 14), (x + s - 2, y + 14), (x + s - 6, y + 20),
               (x + 6, y + 20)], fill=INK)
    d.line([(x + 1, y + 23), (x + s - 1, y + 23)], fill=GREY, width=1)


def icon_quake(d, x, y, s=26):
    pts = [(x + 1, y + 13), (x + 6, y + 13), (x + 9, y + 5), (x + 12, y + 21),
           (x + 15, y + 8), (x + 18, y + 18), (x + 21, y + 13), (x + 25, y + 13)]
    d.line(pts, fill=RED, width=2)


def icon_tennis(d, x, y, s=26):
    c = (x + s / 2, y + s / 2)
    d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], fill=(140, 180, 90),
              outline=INK, width=1)
    d.arc([x + 2, y + 2, x + s - 2, y + s - 2], 300, 60, fill=PAPER2, width=2)
    d.arc([x + 2, y + 2, x + s - 2, y + s - 2], 120, 240, fill=PAPER2, width=2)


def icon_barrel(d, x, y, s=26):
    d.rectangle([x + 7, y + 2, x + s - 7, y + s - 2], fill=INK)
    d.rectangle([x + 7, y + 8, x + s - 7, y + 10], fill=RED)
    d.rectangle([x + 7, y + 16, x + s - 7, y + 18], fill=RED)


def icon_flame(d, x, y, s=26):
    d.polygon([(x + 13, y + 1), (x + 19, y + 10), (x + 23, y + 15),
               (x + 21, y + 22), (x + 13, y + 25), (x + 5, y + 22),
               (x + 3, y + 15), (x + 7, y + 10)], fill=(220, 90, 20))
    d.polygon([(x + 13, y + 10), (x + 17, y + 15), (x + 16, y + 21),
               (x + 10, y + 21), (x + 9, y + 15)], fill=(250, 200, 60))


ICONS = {"drone": icon_drone, "burst": icon_burst, "school": icon_school,
         "cross": icon_cross, "podium": icon_podium, "ship": icon_ship,
         "quake": icon_quake, "tennis": icon_tennis, "barrel": icon_barrel,
         "flame": icon_flame}


# ---------------------------------------------------------------- lead art
def art_ballot(d, x0, y0, w, h):
    """Ballot box + Taiwan flag on sky blue."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    bx, by = x0 + 26, y0 + h - 48
    d.rectangle([bx, by, bx + 104, by + 40], fill=NAVY)
    d.rectangle([bx + 8, by + 8, bx + 96, by + 32], fill=PAPER2)
    d.rectangle([bx + 36, by - 24, bx + 70, by + 2], fill=(255, 255, 255),
                outline=INK, width=1)
    d.line([(bx + 42, by - 10), (bx + 51, by - 1), (bx + 66, by - 20)],
           fill=RED, width=4)
    fx, fy = x0 + w - 118, y0 + 12
    d.rectangle([fx, fy, fx + 92, fy + 56], fill=(200, 30, 30))
    d.rectangle([fx, fy, fx + 46, fy + 28], fill=NAVY)
    d.ellipse([fx + 14, fy + 6, fx + 32, fy + 22], fill=PAPER2)
    d.ellipse([fx + 20, fy + 12, fx + 26, fy + 16], fill=NAVY)


def art_spain(d, x0, y0, w, h):
    """Ballot box + Spanish flag + VOTA paper on sky blue."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    bx, by = x0 + 26, y0 + h - 48
    d.rectangle([bx, by, bx + 104, by + 40], fill=NAVY)
    d.rectangle([bx + 8, by + 8, bx + 96, by + 32], fill=PAPER2)
    d.rectangle([bx + 36, by - 24, bx + 70, by + 2], fill=(255, 255, 255),
                outline=INK, width=1)
    f = font(F_CONDB, 13)
    d.text((bx + 43, by - 20), "VOTA", font=f, fill=RED)
    fx, fy = x0 + w - 118, y0 + 12
    d.rectangle([fx, fy, fx + 92, fy + 56], fill=(200, 30, 30))
    d.rectangle([fx, fy + 14, fx + 92, fy + 42], fill=(250, 200, 40))
    d.rectangle([fx, fy, fx + 92, fy + 56], outline=INK, width=1)


def art_tanker(d, x0, y0, w, h):
    """Tanker on waves with a smoke plume, on sky blue."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    d.ellipse([x0 + w - 90, y0 + 6, x0 + w - 46, y0 + 34], fill=(235, 235, 235))
    d.ellipse([x0 + w - 78, y0 - 2, x0 + w - 58, y0 + 16], fill=(235, 235, 235))
    wy = y0 + h - 34
    d.rectangle([x0, wy, x0 + w, y0 + h], fill=(70, 110, 150))
    d.line([(x0, wy + 8), (x0 + w, wy + 8)], fill=(200, 220, 235), width=2)
    d.line([(x0, wy + 18), (x0 + w, wy + 18)], fill=(200, 220, 235), width=2)
    hx, hy = x0 + 30, wy - 26
    d.rectangle([hx, hy, hx + 210, hy + 22], fill=(40, 40, 40))
    d.rectangle([hx + 8, hy - 14, hx + 60, hy], fill=(40, 40, 40))
    d.rectangle([hx + 70, hy - 10, hx + 120, hy], fill=RED)
    d.rectangle([hx + 130, hy - 10, hx + 180, hy], fill=PAPER2)
    d.line([(hx + 190, hy - 16), (hx + 190, hy)], fill=INK, width=3)
    for mx in (hx + 150, hx + 195):
        d.ellipse([mx - 3, wy - 4, mx + 3, wy + 2], fill=INK)


ART = {"ballot": art_ballot, "spain": art_spain, "tanker": art_tanker}


# ---------------------------------------------------------------- sections
def draw_masthead(d):
    y = 10
    f = font(F_SERIF_BLACK, 58)
    tw = d.textlength(MASTHEAD, font=f)
    d.text(((W - tw) / 2, y), MASTHEAD, font=f, fill=INK)
    y += 66
    f = font(F_CONDB, 14)
    tw = d.textlength(DATELINE, font=f)
    d.text(((W - tw) / 2, y), DATELINE, font=f, fill=INK)
    y += 20
    f = font(F_SERIF, 13)
    tw = d.textlength(SUBLINE, font=f)
    d.text(((W - tw) / 2, y), SUBLINE, font=f, fill=RED)
    return 108


def draw_region_strip(d, y):
    # Justify 11 pills across the content width.
    f = font(F_CONDB, 11)
    cells = []
    total = 0
    for name, count in REGIONS:
        label = "%s %d" % (name, count)
        w = d.textlength(label, font=f) + 18
        cells.append((label, w))
        total += w
    gap = (CW - total) / (len(cells) - 1)
    x = MX
    for label, w in cells:
        d.rectangle([x, y, x + w, y + 22], fill=NAVY)
        d.text((x + 9, y + 5), label, font=f, fill=PAPER2)
        x += w + gap
    return y + 26


def draw_ticker(d, y):
    f = font(F_COND, 11)
    tw = d.textlength(TICKER, font=f)
    if tw > CW:
        warn("ticker too wide: %.0f > %d" % (tw, CW))
    d.text(((W - tw) / 2, y), TICKER, font=f, fill=GREY)
    return y + 18


def draw_leads(d, y0, height=200):
    col_w = (CW - 2 * 16) // 3
    for i, lead in enumerate(LEADS):
        x = MX + i * (col_w + 16)
        head_lines = fit_text(d, lead["head"], font(F_SERIF_BOLD, 20),
                              col_w, max_lines=2, label="lead%d head" % lead["n"])
        body_lines = fit_text(d, lead["body"], font(F_REG, 11),
                              col_w, max_lines=3, label="lead%d body" % lead["n"])
        art_h = (height - 6 - 13 - 2 - 24 * len(head_lines) - 3
                 - 14 * len(body_lines) - 4 - 14 - 2)
        if art_h < 70:
            warn("lead%d art height %d < 70" % (lead["n"], art_h))
        ART[lead["art"]](d, x, y0, col_w, max(art_h, 60))
        yy = y0 + max(art_h, 60) + 6
        f = font(F_CONDB, 12)
        d.text((x, yy), "%d \u00b7 %s" % (lead["n"], lead["kicker"]),
               font=f, fill=RED)
        yy += 15
        f = font(F_SERIF_BOLD, 20)
        for ln in head_lines:
            d.text((x, yy), ln, font=f, fill=INK)
            yy += 24
        yy += 3
        f = font(F_REG, 11)
        for ln in body_lines:
            d.text((x, yy), ln, font=f, fill=INK)
            yy += 14
        yy += 4
        draw_tag(d, x + col_w, yy, lead["tag"], size=9)
    return y0 + height


def draw_numbers(d, y0, height=48):
    rule(d, MX, W - MX, y0, fill=LINE, width=1)
    rule(d, MX, W - MX, y0 + height, fill=LINE, width=1)
    cell_w = (CW - 5 * 10) // 6
    for i, (fig, label) in enumerate(NUMBERS):
        x = MX + i * (cell_w + 10)
        f = font(F_SERIF_BLACK, 24)
        d.text((x, y0 + 4), fig, font=f, fill=RED)
        lines = fit_text(d, label, font(F_COND, 10), cell_w,
                         max_lines=2, label="number%d label" % i)
        f = font(F_COND, 10)
        yy = y0 + 30
        for ln in lines:
            d.text((x, yy), ln, font=f, fill=GREY)
            yy += 11
    return y0 + height + 4


def draw_ten(d, y0, height=182):
    y = section_head(d, MX, y0, "THE DAY IN TEN  \u2014  STORIES 4\u201313")
    col_w = (CW - 4 * 12) // 5
    row_h = (height - (y - y0) - 4) // 2
    for i, item in enumerate(TEN):
        r, c = divmod(i, 5)
        x = MX + c * (col_w + 12)
        yy = y + 4 + r * row_h
        d.text((x, yy + 2), str(item["n"]), font=font(F_CONDB, 10), fill=RED)
        ICONS[item["icon"]](d, x + 11, yy + 2, 22)
        tx = x + 37
        tw = col_w - 37
        head_lines = fit_text(d, item["head"], font(F_BOLD, 11), tw,
                              max_lines=2, label="ten%d head" % item["n"])
        f = font(F_BOLD, 11)
        hy = yy
        for ln in head_lines:
            d.text((tx, hy), ln, font=f, fill=INK)
            hy += 13
        body_lines = fit_text(d, item["body"], font(F_REG, 9.5), tw,
                              max_lines=3, label="ten%d body" % item["n"])
        f = font(F_REG, 9.5)
        by = yy + 28
        for ln in body_lines:
            d.text((tx, by), ln, font=f, fill=INK)
            by += 11.5
        tag_f = font(F_CONDB, 8.5)
        fill = TAG_STYLE[item["tag"]][0]
        d.text((tx, yy + row_h - 13), item["tag"], font=tag_f, fill=fill)
    return y0 + height


def draw_also(d, y0, height=196):
    y = section_head(d, MX, y0, "ALSO ON SUNDAY 29 NOVEMBER  \u2014  STORIES 14\u201348")
    col_w = (CW - 2 * 16) // 3
    rows = 12
    row_h = (height - (y - y0) - 2) / rows
    cols = [ALSO[0:12], ALSO[12:24], ALSO[24:35]]
    f_num = font(F_CONDB, 11.5)
    f_reg = font(F_CONDB, 11.5)
    f_body = font(F_COND, 11.5)
    for ci, col in enumerate(cols):
        x = MX + ci * (col_w + 16)
        for ri, item in enumerate(col):
            yy = y + 2 + ri * row_h
            num = "%d" % item["n"]
            reg = item["region"]
            body = item["body"]
            w_num = d.textlength(num + " ", font=f_num)
            w_reg = d.textlength(reg + " ", font=f_reg)
            w_body = d.textlength(body, font=f_body)
            if w_num + w_reg + w_body > col_w:
                warn("also%d overflows by %.0fpx: %r"
                     % (item["n"], w_num + w_reg + w_body - col_w, body))
                while body and w_num + w_reg + d.textlength(body + "...",
                                                           font=f_body) > col_w:
                    body = body.rsplit(" ", 1)[0]
                body += "..."
            d.text((x, yy), num + " ", font=f_num, fill=RED)
            d.text((x + w_num, yy), reg + " ", font=f_reg, fill=INK)
            d.text((x + w_num + w_reg, yy), body, font=f_body, fill=INK)
    return y0 + height


# ---------------------------------------------------------------- map
def project(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 170.0) / 360.0 * (x1 - x0)
    y = y0 + (78.0 - lat) / 136.0 * (y1 - y0)
    return (x, y)


def spread_pins(pins_xy, box):
    """Place pins on spiral rings so every pair is >= 18px apart.

    Pins are placed in order; each tries rings r = 0, 12, 24, ... 78px at
    12 angles (30 deg steps) and takes the first spot >= 18px from every
    pin already placed and inside the box. Deterministic.
    """
    import math
    placed = []
    for (tx, ty, n) in pins_xy:
        spot = None
        for r in (0, 12, 24, 36, 48, 60, 72, 78):
            for k in range(12):
                a = math.radians(k * 30)
                cx, cy = tx + r * math.cos(a), ty + r * math.sin(a)
                if not (box[0] + 9 <= cx <= box[2] - 9
                        and box[1] + 9 <= cy <= box[3] - 9):
                    continue
                if all((cx - px) ** 2 + (cy - py) ** 2 >= 18.0 ** 2
                       for (px, py, _, _, _) in placed):
                    spot = (cx, cy)
                    break
            if spot:
                break
        if spot is None:
            warn("pin %d could not be spread; using true position" % n)
            spot = (tx, ty)
        placed.append((spot[0], spot[1], n, tx, ty))
    return placed


def verify_pins(placed):
    mind = 1e9
    pair = None
    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            dd = ((placed[i][0] - placed[j][0]) ** 2
                  + (placed[i][1] - placed[j][1]) ** 2) ** 0.5
            if dd < mind:
                mind, pair = dd, (placed[i][2], placed[j][2])
    print("pin check: min pairwise distance %.1fpx (pair %s)" % (mind, pair))
    if mind < 17.0:
        warn("pins too close: min %.1fpx pair %s" % (mind, pair))
    return mind


def draw_map_section(d, y0, height=198):
    map_box = (MX, y0 + 20, MX + 560, y0 + height)
    dc_box = (MX + 576, y0 + 20, W - MX, y0 + height)
    f = font(F_CONDEB, 13)
    d.text((MX, y0), "WHERE IT HAPPENED \u2014 PINS ARE STORIES 1\u201313",
           font=f, fill=INK)
    d.text((dc_box[0], y0), DATECHECK_TITLE, font=f, fill=RED)
    # ocean + continents
    d.rectangle(map_box, fill=SEA)
    for poly in CONTINENTS:
        pts = [project(lon, lat, map_box) for (lon, lat) in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    d.rectangle(map_box, outline=INK, width=1)
    # pins
    pins_xy = [(project(lon, lat, map_box)[0],
                project(lon, lat, map_box)[1], n) for (lon, lat, n) in PINS]
    placed = spread_pins(pins_xy, map_box)
    verify_pins(placed)
    for (cx, cy, n, tx, ty) in placed:
        if abs(cx - tx) > 2 or abs(cy - ty) > 2:
            d.line([(cx, cy), (tx, ty)], fill=GREY, width=1)
            d.ellipse([tx - 1.5, ty - 1.5, tx + 1.5, ty + 1.5], fill=INK)
        fill = RED if n <= 3 else NAVY
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=fill,
                  outline=PAPER2, width=1)
        nf = font(F_CONDB, 9)
        label = str(n)
        lw = d.textlength(label, font=nf)
        d.text((cx - lw / 2, cy - 5), label, font=nf, fill=PAPER2)
    # DATE CHECK box
    d.rectangle(dc_box, outline=RED, width=2)
    f = font(F_REG, 10.5)
    lines = fit_text(d, DATECHECK_BODY, f, dc_box[2] - dc_box[0] - 20,
                     max_lines=12, label="datecheck")
    yy = dc_box[1] + 10
    for ln in lines:
        d.text((dc_box[0] + 10, yy), ln, font=f, fill=INK)
        yy += 14
    if yy > dc_box[3] - 6:
        warn("datecheck overflows box by %.0fpx" % (yy - (dc_box[3] - 6)))
    return y0 + height


def draw_footer(d, y):
    f = font(F_COND, 9)
    lines = fit_text(d, FOOTER, f, CW, max_lines=2, label="footer")
    yy = y
    for ln in lines:
        d.text((MX, yy), ln, font=f, fill=GREY)
        yy += 11
    return yy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    rule(d, MX, W - MX, 8, fill=RED, width=3)
    y = draw_masthead(d)                    # -> 108
    y = draw_region_strip(d, y + 4)         # -> ~138
    y = draw_ticker(d, y + 4)               # -> ~160
    y = draw_leads(d, y + 2, height=200)    # -> ~362
    y = draw_numbers(d, y + 2, height=48)   # -> ~414
    y = draw_ten(d, y + 2, height=182)      # -> ~598
    y = draw_also(d, y + 2, height=196)     # -> ~796
    y = draw_map_section(d, y + 4, height=194)  # -> ~996
    draw_footer(d, y + 2)                   # -> ~1020
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, optimize=True)
    data = open(out, "rb").read()
    print("entry.png: %d bytes  sha256 %s" % (len(data),
          hashlib.sha256(data).hexdigest()))
    print("warnings: %d" % len(WARNINGS))
    for w in WARNINGS:
        print("  -", w)
    # sanity: story + region counts
    total = len(LEADS) + len(TEN) + len(ALSO)
    print("stories: %d (leads %d + ten %d + also %d); regions sum %d"
          % (total, len(LEADS), len(TEN), len(ALSO),
             sum(c for _, c in REGIONS)))
    assert total == 48, total
    assert sum(c for _, c in REGIONS) == 48


if __name__ == "__main__":
    main()
