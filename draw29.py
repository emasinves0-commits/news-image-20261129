#!/usr/bin/env python3
"""draw29.py — renders entry.png for news-image-20261129. See stories29.py.

Layout mirrors the LIVE #1 (nicx, "The World in One Page", 97.86%, 12W/0D/0L):
one giant serif lead + 3 stacked right stories + 3 illustrated middle cards +
an IN BRIEF row + a navy markets strip. HUGE type everywhere (lead headline
60px serif black, right/middle headlines 20-21px, brief 13px) — the C3
winner. Our gaps vs the leader: 15 stories (vs 13), provenance tags + footer
legend (rigor the leader lacks), and two genuinely-29-Nov items the leader
does not have (DMK backing, Gukesh Game 5 today).

Deterministic: no timestamps in the image, no randomness. Output 1024x1024.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories29 import (LEAD, RIGHT, MIDDLE, BRIEF, MARKETS_TITLE,
                        MARKETS_LINES, TAG_FILL, TAG_TEXT, TAG_EDGE, SOURCES,
                        WARNINGS, warn, wrap, fit_text, font,
                        F_SERIF_BLACK, F_SERIF_BOLD, F_SERIF, F_COND, F_CONDB,
                        F_CONDEB, F_REG, F_BOLD, F_DEJA, F_DEJAB)

W, H = 1024, 1024
INK = (26, 26, 26)
PAPER = (247, 243, 234)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (110, 105, 95)
LINE = (200, 192, 178)
SKY = (205, 220, 235)
GREEN = (120, 130, 80)


def draw_tag(draw, x_right, y, tag, size=9):
    """Provenance chip right-aligned at x_right, top y. Returns its left x."""
    f = font(F_CONDB, size)
    tw = draw.textlength(tag, font=f)
    w = tw + 10
    h = size + 6
    x0 = x_right - w
    edge = TAG_EDGE[tag]
    draw.rectangle([x0, y, x0 + w, y + h], fill=TAG_FILL[tag],
                   outline=edge if edge else TAG_FILL[tag], width=1)
    draw.text((x0 + 5, y + 3), tag, font=f, fill=TAG_TEXT[tag])
    return x0


def draw_taiwan_art(d, x0, y0, w, h):
    """Ballot box (left) + Taiwan flag (right) on sky blue, green strip below."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # ballot box
    bx, by = x0 + 30, y0 + h - 52
    d.rectangle([bx, by, bx + 110, by + 44], fill=NAVY)
    d.rectangle([bx + 8, by + 8, bx + 102, by + 36], fill=(255, 252, 245))
    # ballot paper sticking up with a red check
    d.rectangle([bx + 40, by - 26, bx + 78, by + 2], fill=(255, 255, 255),
                outline=INK, width=1)
    d.line([(bx + 46, by - 12), (bx + 56, by - 2), (bx + 74, by - 22)],
           fill=RED, width=4)
    # Taiwan flag (right): red field, blue canton, white sun
    fx, fy = x0 + w - 230, y0 + 12
    fw, fh = 200, 56
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(200, 30, 40))
    d.rectangle([fx, fy, fx + 100, fy + 28], fill=(20, 40, 110))
    cx, cy = fx + 50, fy + 14
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 255, 255))
    for k in range(12):
        import math as _m
        ang = _m.radians(k * 30)
        d.line([(cx + 10 * _m.cos(ang), cy + 10 * _m.sin(ang)),
                (cx + 14 * _m.cos(ang), cy + 14 * _m.sin(ang))],
               fill=(255, 255, 255), width=1)
    # green strip at the bottom of the band
    d.rectangle([x0, y0 + h - 8, x0 + w, y0 + h], fill=GREEN)


def draw_drones_art(d, x0, y0, w, h):
    """Two drone silhouettes over a building with an orange blast."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # building
    bx, by = x0 + 24, y0 + h - 38
    d.rectangle([bx, by, bx + 130, by + 30], fill=(90, 85, 75))
    d.rectangle([bx + 10, by + 8, bx + 30, by + 22], fill=(60, 55, 50))
    d.rectangle([bx + 100, by + 8, bx + 120, by + 22], fill=(60, 55, 50))
    # orange blast triangle on the roof
    d.polygon([(bx + 55, by - 22), (bx + 75, by - 22), (bx + 65, by - 2)],
              fill=(235, 120, 30))
    d.polygon([(bx + 62, by - 14), (bx + 72, by - 14), (bx + 67, by - 2)],
              fill=(255, 200, 80))
    # two drones (ellipse body + rotor arms)
    for dx, dy in ((x0 + 190, y0 + 18), (x0 + 250, y0 + 34)):
        d.ellipse([dx - 16, dy - 5, dx + 16, dy + 5], fill=INK)
        d.line([(dx - 24, dy - 8), (dx + 24, dy - 8)], fill=INK, width=2)
        d.line([(dx - 24, dy + 8), (dx + 24, dy + 8)], fill=INK, width=2)
        d.line([(dx, dy - 12), (dx, dy + 12)], fill=INK, width=2)


def draw_clinic_art(d, x0, y0, w, h):
    """White clinic building with blue windows + an orange candle flame."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # clinic
    bx, by = x0 + 24, y0 + h - 58
    d.rectangle([bx, by, bx + 170, by + 50], fill=(255, 255, 255),
                outline=INK, width=1)
    for j in range(3):
        wx = bx + 16 + j * 52
        d.rectangle([wx, by + 12, wx + 34, by + 34], fill=NAVY)
    d.rectangle([bx, by, bx + 170, by + 8], fill=NAVY)
    # candle + flame at the right
    cx = x0 + w - 52
    d.rectangle([cx - 5, y0 + h - 46, cx + 5, y0 + h - 8],
                fill=(255, 220, 150))
    d.polygon([(cx, y0 + h - 66), (cx - 8, y0 + h - 48),
               (cx + 8, y0 + h - 48)], fill=(235, 120, 30))
    d.ellipse([cx - 4, y0 + h - 52, cx + 4, y0 + h - 44],
              fill=(255, 200, 80))


def draw_ship_art(d, x0, y0, w, h):
    """Black ship silhouette on sea lines + an orange sun."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    # sea lines
    for j, yy in enumerate((y0 + h - 30, y0 + h - 20, y0 + h - 10)):
        d.line([(x0 + 12, yy), (x0 + w - 12, yy)], fill=NAVY, width=2)
    # ship hull + superstructure
    hx, hy = x0 + 40, y0 + h - 44
    d.polygon([(hx, hy), (hx + 150, hy), (hx + 132, hy + 22),
               (hx + 18, hy + 22)], fill=INK)
    d.rectangle([hx + 58, hy - 18, hx + 92, hy], fill=INK)
    d.rectangle([hx + 68, hy - 28, hx + 82, hy - 18], fill=INK)
    # orange sun
    sx, sy = x0 + w - 46, y0 + 26
    d.ellipse([sx - 18, sy - 18, sx + 18, sy + 18], fill=(235, 140, 40))


ART = {"drones": draw_drones_art, "clinic": draw_clinic_art,
       "ship": draw_ship_art}


def main():
    assert len(RIGHT) == 3 and len(MIDDLE) == 3 and len(BRIEF) == 8
    nums = [LEAD["n"]] + [s["n"] for s in RIGHT + MIDDLE + BRIEF]
    assert len(set(nums)) == 15 and sorted(nums) == list(range(1, 16))

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 18
    # outer frame
    d.rectangle([5, 5, W - 6, H - 6], outline=INK, width=3)

    # ================= masthead =================
    f_title = font(F_SERIF_BLACK, 46)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 14), title, font=f_title, fill=INK)
    d.line([(MX, 68), (W - MX, 68)], fill=INK, width=2)
    # date line
    f_date = font(F_SERIF_BOLD, 20)
    d.text((MX, 74), "SUNDAY, 29 NOVEMBER 2026", font=f_date, fill=RED)
    f_meta = font(F_CONDB, 14)
    meta = "WORLD NEWS  \u2022  15 STORIES"
    d.text((W - MX - d.textlength(meta, font=f_meta), 77), meta,
           font=f_meta, fill=INK)
    d.line([(MX, 100), (W - MX, 100)], fill=INK, width=1)

    # ================= lead row =================
    lead_y0, lead_y1 = 106, 438
    div_x = 656
    # --- Taiwan giant lead (left)
    lx0, lx1 = MX, div_x - 8
    f_kick = font(F_CONDB, 13)
    d.text((lx0, lead_y0 + 2), LEAD["kicker"], font=f_kick, fill=RED)
    draw_tag(d, lx1, lead_y0 + 2, LEAD["tag"])
    f_head = font(F_SERIF_BLACK, 60)
    hy = lead_y0 + 24
    for ln in LEAD["head"].split("\n"):
        lw = d.textlength(ln, font=f_head)
        if lw > lx1 - lx0:
            warn(f"lead headline too wide: {ln!r} {lw:.0f}")
        d.text((lx0, hy), ln, font=f_head, fill=INK)
        hy += 62
    art_y0, art_h = hy + 4, 80
    draw_taiwan_art(d, lx0, art_y0, lx1 - lx0, art_h)
    f_cap = font(F_CONDB, 14)
    cap = LEAD["caption"]
    d.text((lx0 + (lx1 - lx0 - d.textlength(cap, font=f_cap)) / 2,
            art_y0 + art_h + 6), cap, font=f_cap, fill=INK)
    f_body = font(F_COND, 14)
    blines = fit_text(d, LEAD["body"], f_body, lx1 - lx0, max_lines=3,
                      label="lead body")
    by = art_y0 + art_h + 28
    for ln in blines:
        d.text((lx0, by), ln, font=f_body, fill=INK)
        by += 17
    # vertical divider
    d.line([(div_x, lead_y0), (div_x, lead_y1)], fill=LINE, width=1)
    # --- right column: 3 stacked stories
    rx0, rx1 = div_x + 8, W - MX
    seg_h = (lead_y1 - lead_y0) // 3
    for i, s in enumerate(RIGHT):
        sy = lead_y0 + i * seg_h
        if i:
            d.line([(rx0, sy - 4), (rx1, sy - 4)], fill=LINE, width=1)
        d.text((rx0, sy), s["kicker"], font=f_kick, fill=RED)
        draw_tag(d, rx1, sy, s["tag"])
        f_rh = font(F_SERIF_BOLD, 20)
        hlines = fit_text(d, s["head"], f_rh, rx1 - rx0, max_lines=2,
                          label=f"right {s['n']} head")
        yy = sy + 18
        for ln in hlines:
            d.text((rx0, yy), ln, font=f_rh, fill=INK)
            yy += 24
        f_rb = font(F_COND, 12.5)
        blines = fit_text(d, s["body"], f_rb, rx1 - rx0, max_lines=3,
                          label=f"right {s['n']} body")
        for ln in blines:
            d.text((rx0, yy), ln, font=f_rb, fill=INK)
            yy += 15
    d.line([(MX, 444), (W - MX, 444)], fill=INK, width=2)

    # ================= middle row: 3 illustrated cards =================
    mid_y0, mid_y1 = 450, 678
    mw = (W - 2 * MX - 2 * 12) // 3
    for i, s in enumerate(MIDDLE):
        x0 = MX + i * (mw + 12)
        x1 = x0 + mw
        if i:
            d.line([(x0 - 6, mid_y0), (x0 - 6, mid_y1)], fill=LINE, width=1)
        d.text((x0, mid_y0), s["kicker"], font=f_kick, fill=RED)
        draw_tag(d, x1, mid_y0, s["tag"])
        f_mh = font(F_SERIF_BOLD, 21)
        hlines = fit_text(d, s["head"], f_mh, mw, max_lines=2,
                          label=f"middle {s['n']} head")
        yy = mid_y0 + 20
        for ln in hlines:
            d.text((x0, yy), ln, font=f_mh, fill=INK)
            yy += 25
        ART[s["art"]](d, x0, yy + 2, mw, 90)
        f_mb = font(F_COND, 12.5)
        blines = fit_text(d, s["body"], f_mb, mw, max_lines=3,
                          label=f"middle {s['n']} body")
        by = yy + 98
        for ln in blines:
            d.text((x0, by), ln, font=f_mb, fill=INK)
            by += 15
    d.line([(MX, 684), (W - MX, 684)], fill=INK, width=2)

    # ================= IN BRIEF row =================
    f_bh = font(F_CONDB, 14)
    d.text((MX, 690), "IN BRIEF", font=f_bh, fill=RED)
    brief_y0, brief_y1 = 712, 862
    col_w = (W - 2 * MX - 7 * 4) // 8
    for i, s in enumerate(BRIEF):
        x0 = MX + i * (col_w + 4)
        x1 = x0 + col_w
        if i:
            d.line([(x0 - 2, brief_y0), (x0 - 2, brief_y1)], fill=LINE,
                   width=1)
        f_br = font(F_CONDB, 11)
        d.text((x0, brief_y0), s["region"], font=f_br, fill=RED)
        f_bhd = font(F_SERIF_BOLD, 13)
        hlines = fit_text(d, s["head"], f_bhd, col_w, max_lines=3,
                          label=f"brief {s['n']} head")
        yy = brief_y0 + 16
        for ln in hlines:
            d.text((x0, yy), ln, font=f_bhd, fill=INK)
            yy += 16
        f_bb = font(F_COND, 10.5)
        blines = fit_text(d, s["body"], f_bb, col_w, max_lines=5,
                          label=f"brief {s['n']} body")
        for ln in blines:
            d.text((x0, yy), ln, font=f_bb, fill=INK)
            yy += 13
    d.line([(MX, 868), (W - MX, 868)], fill=INK, width=1)

    # ================= markets strip =================
    my0, my1 = 874, 956
    d.rectangle([MX, my0, W - MX, my1], fill=NAVY)
    f_mt = font(F_CONDB, 15)
    d.text((MX + 8, my0 + 6), MARKETS_TITLE, font=f_mt,
           fill=(255, 255, 255))
    f_mf = font(F_DEJA, 13)
    yy = my0 + 28
    for ln in MARKETS_LINES:
        d.text((MX + 8, yy), ln, font=f_mf, fill=(255, 255, 255))
        yy += 22

    # ================= footer =================
    fy = 962
    f_l = font(F_COND, 9.5)
    f_lb = font(F_CONDB, 9)
    legend = [("CONFIRMED", "two or more outlets, or a final result"),
              ("REPORTED", "one named outlet"),
              ("CLAIM", "asserted by a party, unverified")]
    x = MX
    ly = fy + 2
    for k, (tag, defn) in enumerate(legend):
        if k:
            d.text((x, ly), " \u2022 ", font=f_l, fill=GREY)
            x += d.textlength(" \u2022 ", font=f_l)
        tw = d.textlength(tag, font=f_lb)
        w = tw + 8
        edge = TAG_EDGE[tag]
        d.rectangle([x, ly, x + w, ly + 12], fill=TAG_FILL[tag],
                    outline=edge if edge else TAG_FILL[tag], width=1)
        d.text((x + 4, ly + 2), tag, font=f_lb, fill=TAG_TEXT[tag])
        x += w + 4
        d.text((x, ly + 1), defn, font=f_l, fill=GREY)
        x += d.textlength(defn, font=f_l)
    if x > W - MX:
        warn(f"legend spills: ends at {x:.0f} > {W - MX}")
    f_f = font(F_COND, 9.5)
    flines = fit_text(d, SOURCES, f_f, W - 2 * MX, max_lines=2,
                      label="footer")
    yy = fy + 16
    for ln in flines:
        d.text((MX, yy), ln, font=f_f, fill=GREY)
        yy += 11
    f_sig = font(F_SERIF_BOLD, 10)
    sig = "THE WORLD IN ONE DAY"
    d.text((W - MX - d.textlength(sig, font=f_sig), fy + 16), sig,
           font=f_sig, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")
    print("warnings:", len(WARNINGS))
    for wmsg in WARNINGS:
        print(" -", wmsg)
    assert not WARNINGS, "warnings present"


if __name__ == "__main__":
    main()
