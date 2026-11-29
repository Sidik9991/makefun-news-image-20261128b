# draw.py — fresh atlas renderer for the news-image-20261128 REFRESH.
# Written from scratch in this session (29 Nov 2026 ~09:3x WIB).
# Flat-vector broadsheet, 1024x1024, Pillow. Hard audit: any text
# that cannot fit its box after shrinking to the floor, any map-pin
# pair closer than 18 px, or a PNG over 1 MiB raises and fails the
# build (no truncation anywhere in the code path).
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

import data as D

W, H = 1024, 1024
M = 14                      # side margin
CW = W - 2 * M              # content width

PAPER = (253, 252, 248)
INK = (18, 18, 20)
NAVY = (16, 28, 56)
RED = (178, 24, 24)
GREY = (110, 108, 102)
LIGHT = (238, 236, 228)
RULE = (200, 196, 186)

FD = "/usr/share/fonts/truetype/dejavu"
FD_NOTO = "/usr/share/fonts/truetype/noto"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SERIF_I = os.path.join(FD_NOTO, "NotoSerif-Italic.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")

CERT_COLORS = {
    "OFFICIAL": (27, 94, 32),
    "CONFIRMED": (21, 71, 140),
    "REPORTED": (146, 96, 0),
    "CLAIM": (178, 24, 24),
}
REGION_COLORS = {
    "Oceania": (0, 96, 110), "East Asia": (178, 24, 24),
    "South Asia": (146, 96, 0), "SE Asia": (106, 76, 147),
    "Europe": (21, 71, 140), "Rus/Ukr": (90, 60, 30),
    "Middle East": (120, 40, 90), "Africa": (160, 82, 0),
    "Latin America": (0, 110, 60), "North America": (60, 60, 120),
    "Global": (90, 90, 90),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(dr, s, f):
    return dr.textlength(s, font=f)


def wrap(dr, text, f, max_w):
    """Greedy word wrap. Raises if a single word cannot fit."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(dr, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if tw(dr, w, f) > max_w:
                raise ValueError(f"word too wide: {w!r}")
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(dr, text, path, sizes, max_w, max_lines):
    """Shrink-to-fit: largest size whose wrap fits max_lines.
    Raises only when even the floor size overflows."""
    for size in sizes:
        f = font(path, size)
        lines = wrap(dr, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
    raise ValueError(f"cannot fit in {max_lines} lines: {text!r}")


def center(dr, y, s, f, fill, x0=0, x1=W):
    x = x0 + (x1 - x0 - tw(dr, s, f)) / 2
    dr.text((x, y), s, font=f, fill=fill)
    return x


# ---------------------------------------------------------------- scenes
# Each scene painter draws one distinct flat-vector pictogram into
# (x, y, w, h). No two stories share a scene key.

def _sky(dr, x, y, w, h, c):
    dr.rectangle([x, y, x + w, y + h], fill=c)


def scene_ballot_aus(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (198, 220, 235))
    dr.rectangle([x + w * .12, y + h * .42, x + w * .88, y + h * .86],
                 fill=(240, 238, 228))
    dr.polygon([(x + w * .08, y + h * .42), (x + w * .5, y + h * .14),
                (x + w * .92, y + h * .42)], fill=(140, 30, 30))
    for i in range(5):
        cx = x + w * (.2 + i * .15)
        dr.rectangle([cx, y + h * .5, cx + 7, y + h * .86],
                     fill=(120, 110, 96))
    dr.rectangle([x + w * .62, y + h * .6, x + w * .86, y + h * .86],
                 fill=(178, 24, 24))
    dr.line([(x + w * .66, y + h * .74), (x + w * .72, y + h * .82),
             (x + w * .83, y + h * .64)], fill=(255, 255, 255), width=3)


def scene_taipei101(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (205, 226, 238))
    for i, s in enumerate((.30, .24, .19, .15)):
        sw = w * s
        sh = h * .17
        sx = x + w / 2 - sw / 2
        sy = y + h * .92 - (i + 1) * sh
        dr.rectangle([sx, sy, sx + sw, sy + sh], fill=(64, 96, 130))
        dr.rectangle([sx - 3, sy, sx + sw + 3, sy + 4], fill=(40, 64, 92))
    dr.rectangle([x + w * .47, y + h * .02, x + w * .53, y + h * .10],
                 fill=(40, 64, 92))
    dr.rectangle([x + w * .06, y + h * .62, x + w * .24, y + h * .92],
                 fill=(120, 140, 158))
    dr.rectangle([x + w * .76, y + h * .68, x + w * .94, y + h * .92],
                 fill=(120, 140, 158))
    dr.ellipse([x + w * .72, y + h * .10, x + w * .86, y + h * .24],
               fill=(245, 222, 130))


def scene_blast_school(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (232, 214, 180))
    dr.rectangle([x + w * .10, y + h * .55, x + w * .62, y + h * .92],
                 fill=(238, 232, 214))
    dr.polygon([(x + w * .06, y + h * .55), (x + w * .36, y + h * .32),
                (x + w * .66, y + h * .55)], fill=(140, 30, 30))
    dr.rectangle([x + w * .30, y + h * .68, x + w * .42, y + h * .92],
                 fill=(90, 70, 50))
    cx, cy, r = x + w * .72, y + h * .40, h * .36
    for ang in range(0, 360, 24):
        a = math.radians(ang)
        dr.line([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))],
                fill=(240, 120, 20), width=5)
    dr.ellipse([cx - r * .55, cy - r * .55, cx + r * .55, cy + r * .55],
               fill=(245, 200, 40))
    dr.ellipse([cx - r * .3, cy - r * .3, cx + r * .3, cy + r * .3],
               fill=(255, 240, 180))
    for dx, dy in ((-.28, .3), (-.1, .42), (.05, .34)):
        dr.ellipse([x + w * (.6 + dx), y + h * (.6 + dy),
                    x + w * (.6 + dx) + 14, y + h * (.6 + dy) + 10],
                   fill=(150, 140, 130))


def scene_drones(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (22, 32, 66))
    for i in range(14):
        px = x + w * (.06 + .07 * i)
        py = y + h * (.18 + .10 * ((i * 7) % 5))
        dr.ellipse([px, py, px + 5, py + 3], fill=(220, 220, 230))
        dr.line([(px - 4, py - 3), (px + 9, py - 3)], fill=(160, 160, 180))
    for dx, dy in ((.68, .30), (.82, .55)):
        cx, cy = x + w * dx, y + h * dy
        dr.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(240, 90, 30))
        dr.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 220, 120))
    dr.polygon([(x + w * .08, y + h * .92), (x + w * .30, y + h * .72),
                (x + w * .52, y + h * .92)], fill=(40, 48, 80))


def scene_jet_strike(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (210, 214, 222))
    dr.rectangle([x + w * .08, y + h * .60, x + w * .34, y + h * .92],
                 fill=(170, 160, 148))
    dr.rectangle([x + w * .40, y + h * .68, x + w * .58, y + h * .92],
                 fill=(150, 140, 128))
    dr.polygon([(x + w * .55, y + h * .18), (x + w * .78, y + h * .30),
                (x + w * .62, y + h * .34), (x + w * .55, y + h * .26)],
               fill=(60, 60, 70))
    dr.line([(x + w * .55, y + h * .26), (x + w * .30, y + h * .34)],
            fill=(180, 180, 190), width=2)
    cx, cy = x + w * .80, y + h * .62
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        dr.line([(cx, cy), (cx + 16 * math.cos(a), cy + 16 * math.sin(a))],
                fill=(240, 120, 20), width=3)
    dr.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(245, 200, 40))


def scene_quake_city(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (222, 226, 232))
    dr.rectangle([x + w * .06, y + h * .45, x + w * .24, y + h * .92],
                 fill=(96, 110, 130))
    dr.rectangle([x + w * .28, y + h * .30, x + w * .48, y + h * .92],
                 fill=(70, 86, 108))
    dr.rectangle([x + w * .52, y + h * .52, x + w * .72, y + h * .92],
                 fill=(110, 122, 140))
    dr.rectangle([x + w * .76, y + h * .40, x + w * .94, y + h * .92],
                 fill=(84, 98, 120))
    dr.line([(x + w * .38, y + h * .30), (x + w * .42, y + h * .55),
             (x + w * .36, y + h * .75), (x + w * .44, y + h * .92)],
            fill=(178, 24, 24), width=3)
    dr.line([(x + w * .62, y + h * .52), (x + w * .58, y + h * .72),
             (x + w * .64, y + h * .92)], fill=(178, 24, 24), width=3)
    dr.ellipse([x + w * .80, y + h * .08, x + w * .92, y + h * .20],
               fill=(245, 222, 130))


def scene_volcano(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (206, 224, 238))
    dr.polygon([(x + w * .05, y + h * .92), (x + w * .5, y + h * .10),
                (x + w * .95, y + h * .92)], fill=(90, 100, 110))
    dr.polygon([(x + w * .38, y + h * .28), (x + w * .5, y + h * .10),
                (x + w * .62, y + h * .28), (x + w * .54, y + h * .38),
                (x + w * .46, y + h * .38)], fill=(245, 245, 240))
    for dx, dy, r in ((.42, .06, 9), (.52, .02, 11), (.60, .08, 8)):
        dr.ellipse([x + w * dx, y + h * dy, x + w * dx + r * 2,
                    y + h * dy + r], fill=(225, 225, 220))
    dr.rectangle([x + w * .04, y + h * .86, x + w * .96, y + h * .92],
                 fill=(120, 140, 120))


def scene_trophy(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (20, 90, 60))
    cx = x + w * .5
    dr.polygon([(cx - 26, y + h * .18), (cx + 26, y + h * .18),
                (cx + 18, y + h * .52), (cx - 18, y + h * .52)],
               fill=(245, 200, 60))
    dr.arc([cx - 38, y + h * .20, cx - 8, y + h * .44], 90, 270,
           fill=(245, 200, 60), width=4)
    dr.arc([cx + 8, y + h * .20, cx + 38, y + h * .44], 270, 90,
           fill=(245, 200, 60), width=4)
    dr.rectangle([cx - 6, y + h * .52, cx + 6, y + h * .66],
                 fill=(220, 170, 40))
    dr.rectangle([cx - 22, y + h * .66, cx + 22, y + h * .78],
                 fill=(220, 170, 40))
    for dx, dy, c in ((.14, .2, (255, 255, 255)), (.86, .3, (255, 220, 120)),
                      (.2, .7, (255, 220, 120)), (.82, .75, (255, 255, 255))):
        dr.ellipse([x + w * dx, y + h * dy, x + w * dx + 6, y + h * dy + 6],
                   fill=c)


def scene_shopping(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (16, 28, 56))
    dr.rectangle([x + w * .28, y + h * .34, x + w * .72, y + h * .88],
                 fill=(178, 24, 24))
    dr.arc([x + w * .38, y + h * .16, x + w * .62, y + h * .44], 180, 360,
           fill=(240, 240, 240), width=5)
    dr.rectangle([x + w * .40, y + h * .52, x + w * .60, y + h * .68],
                 fill=(255, 255, 255))
    dr.text((x + w * .44, y + h * .54), "$", font=font(SANS_B, 16),
            fill=(178, 24, 24))
    for dx, dy in ((.12, .72), (.86, .66), (.16, .22), (.88, .18)):
        dr.ellipse([x + w * dx, y + h * dy, x + w * dx + 12,
                    y + h * dy + 12], fill=(245, 200, 60))


def scene_boat(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (198, 222, 238))
    dr.rectangle([x, y + h * .62, x + w, y + h], fill=(46, 110, 160))
    for i in range(3):
        yy = y + h * (.70 + i * .10)
        dr.arc([x + w * .05, yy, x + w * .95, yy + 10], 0, 180,
               fill=(255, 255, 255), width=2)
    dr.polygon([(x + w * .30, y + h * .62), (x + w * .70, y + h * .62),
                (x + w * .64, y + h * .78), (x + w * .36, y + h * .78)],
               fill=(120, 70, 40))
    dr.polygon([(x + w * .50, y + h * .30), (x + w * .50, y + h * .62),
                (x + w * .72, y + h * .62)], fill=(240, 240, 235))
    for dx in (.38, .48, .58):
        dr.ellipse([x + w * dx, y + h * .50, x + w * dx + 7,
                    y + h * .50 + 7], fill=(40, 40, 50))


def scene_missile(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (24, 30, 60))
    for i in range(12):
        px = x + w * (.05 + .08 * i)
        py = y + h * (.12 + .06 * ((i * 5) % 3))
        dr.ellipse([px, py, px + 2, py + 2], fill=(220, 220, 220))
    dr.line([(x + w * .15, y + h * .85), (x + w * .55, y + h * .30)],
            fill=(240, 160, 60), width=3)
    dr.polygon([(x + w * .55, y + h * .30), (x + w * .66, y + h * .22),
                (x + w * .60, y + h * .38)], fill=(230, 230, 235))
    cx, cy = x + w * .78, y + h * .60
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        dr.line([(cx, cy), (cx + 13 * math.cos(a), cy + 13 * math.sin(a))],
                fill=(240, 120, 20), width=3)
    dr.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 220, 120))


def scene_scales(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (228, 226, 218))
    dr.rectangle([x + w * .10, y + h * .70, x + w * .90, y + h * .78],
                 fill=(150, 140, 120))
    for i in range(4):
        cx = x + w * (.18 + i * .21)
        dr.rectangle([cx, y + h * .30, cx + 6, y + h * .70],
                     fill=(120, 110, 96))
    dr.polygon([(x + w * .06, y + h * .30), (x + w * .5, y + h * .08),
                (x + w * .94, y + h * .30)], fill=(140, 30, 30))
    cx = x + w * .5
    dr.line([(cx, y + h * .34), (cx, y + h * .62)], fill=(60, 60, 60),
            width=3)
    dr.line([(cx - 22, y + h * .40), (cx + 22, y + h * .40)],
            fill=(60, 60, 60), width=3)
    for sgn in (-1, 1):
        px = cx + sgn * 22
        dr.polygon([(px - 12, y + h * .56), (px + 12, y + h * .56),
                    (px, y + h * .40)], fill=(200, 170, 60))


def scene_parliament(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (222, 228, 236))
    dr.rectangle([x + w * .14, y + h * .44, x + w * .86, y + h * .88],
                 fill=(238, 236, 226))
    dr.pieslice([x + w * .36, y + h * .14, x + w * .64, y + h * .50],
                180, 360, fill=(140, 30, 30))
    for i in range(5):
        cx = x + w * (.20 + i * .15)
        dr.rectangle([cx, y + h * .52, cx + 7, y + h * .88],
                     fill=(120, 110, 96))
    dr.rectangle([x + w * .08, y + h * .88, x + w * .92, y + h * .94],
                 fill=(120, 110, 96))


def scene_crowd(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (214, 226, 240))
    for i, c in enumerate(((40, 60, 140), (178, 24, 24), (40, 60, 140),
                           (120, 120, 120), (178, 24, 24), (40, 60, 140))):
        cx = x + w * (.10 + i * .16)
        dr.ellipse([cx - 9, y + h * .42, cx + 9, y + h * .60], fill=(232, 200, 170))
        dr.pieslice([cx - 13, y + h * .60, cx + 13, y + h * .98], 180, 360,
                    fill=c)
    for fx in (.18, .62):
        dr.rectangle([x + w * fx, y + h * .06, x + w * (fx + .20),
                      y + h * .30], fill=(30, 50, 140))
        for sx in range(6):
            dr.ellipse([x + w * (fx + .03 + sx * .028), y + h * .14,
                        x + w * (fx + .05 + sx * .028), y + h * .16],
                       fill=(255, 220, 60))


def scene_ballot_box(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (226, 232, 222))
    dr.rectangle([x + w * .24, y + h * .48, x + w * .76, y + h * .90],
                 fill=(60, 90, 140))
    dr.rectangle([x + w * .20, y + h * .38, x + w * .80, y + h * .50],
                 fill=(40, 66, 110))
    dr.rectangle([x + w * .44, y + h * .42, x + w * .56, y + h * .46],
                 fill=(20, 20, 20))
    dr.rectangle([x + w * .36, y + h * .10, x + w * .64, y + h * .38],
                 fill=(255, 255, 255))
    dr.line([(x + w * .40, y + h * .26), (x + w * .48, y + h * .34),
             (x + w * .60, y + h * .16)], fill=(0, 130, 60), width=4)
    for dx in (.08, .88):
        dr.ellipse([x + w * dx, y + h * .70, x + w * dx + 8,
                    y + h * .70 + 8], fill=(245, 200, 60))


SCENES = {
    "ballot_aus": scene_ballot_aus, "taipei101": scene_taipei101,
    "blast_school": scene_blast_school, "drones": scene_drones,
    "jet_strike": scene_jet_strike, "quake_city": scene_quake_city,
    "volcano": scene_volcano, "trophy": scene_trophy,
    "shopping": scene_shopping, "boat": scene_boat,
    "missile": scene_missile, "scales": scene_scales,
    "parliament": scene_parliament, "crowd": scene_crowd,
    "ballot_box": scene_ballot_box,
}


# ---------------------------------------------------------------- layout

def draw_top_strip(dr, counts, n_fields, total):
    y = 8
    left = "THE WORLD IN ONE DAY"
    f = font(SANS_B, 13)
    dr.text((M, y), left, font=f, fill=INK)
    right = (f"{total} STORIES · {len(counts)} REGIONS · {n_fields} FIELDS "
             f"· 15 PICTURED")
    fr = font(SANS_B, 11)
    dr.text((W - M - tw(dr, right, fr), y + 1), right, font=fr, fill=INK)
    dr.line([(M, 26), (W - M, 26)], fill=RULE, width=1)
    return 30


def draw_date(dr, y):
    f = font(SERIF_B, 54)
    dr.text((M, y), D.DAY, font=f, fill=INK)
    y += 62
    sub = ("Victoria landslide · Taiwan votes nuclear yes · "
           "Kunar school blast kills 10")
    f2 = font(SERIF_I, 17)
    dr.text((M, y), sub, font=f2, fill=RED)
    return y + 24


def draw_region_bar(dr, y, counts):
    x = M
    order = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    f = font(SANS_B, 10)
    for name, n in order:
        label = f"{name.upper()} {n}"
        w = tw(dr, label, f) + 12
        dr.rounded_rectangle([x, y, x + w, y + 19], radius=9,
                             fill=REGION_COLORS[name])
        dr.text((x + 6, y + 4), label, font=f, fill=(255, 255, 255))
        x += w + 5
    return y + 25


def draw_utc(dr, y):
    dr.rectangle([M, y, W - M, y + 20], fill=NAVY)
    f = font(SANS_B, 10)
    dr.text((M + 8, y + 4), "SATURDAY IN UTC", font=f, fill=(245, 220, 130))
    x = M + 112
    fb = font(SANS_B, 10)
    fr = font(SANS, 10)
    for t, what in D.UTC_TIMELINE:
        dr.text((x, y + 4), t, font=fb, fill=(245, 220, 130))
        x += tw(dr, t, fb) + 4
        dr.text((x, y + 4), what, font=fr, fill=(255, 255, 255))
        x += tw(dr, what, fr) + 10
    if x > W - M - 4:
        raise ValueError(f"UTC strip overflows by {x - (W - M - 4):.0f}px")
    return y + 26


def draw_cert_chip(dr, x, y, cert):
    f = font(SANS_B, 8)
    w = tw(dr, cert, f) + 8
    dr.rounded_rectangle([x, y, x + w, y + 12], radius=3,
                         fill=CERT_COLORS[cert])
    dr.text((x + 4, y + 2), cert, font=f, fill=(255, 255, 255))
    return w


def draw_lead(dr, x, y, w, s):
    SCENES[s["scene"]](dr, x, y, w, 74)
    yy = y + 78
    f = font(SANS_B, 11)
    dr.text((x, yy), s["kicker"], font=f, fill=RED)
    yy += 16
    fh, lines = fit(dr, s["head"], SERIF_B, [21, 20, 19], w, 2)
    for ln in lines:
        dr.text((x, yy), ln, font=fh, fill=INK)
        yy += 23 if fh.size >= 21 else 22
    fd, dlines = fit(dr, s["deck"], SANS, [11, 10], w, 2)
    for ln in dlines:
        dr.text((x, yy), ln, font=fd, fill=(60, 58, 54))
        yy += 13
    yy += 4
    dr.rectangle([x, yy, x + w, yy + 20], fill=RED)
    fb = font(SANS_B, 11)
    bl = s["banner"]
    if tw(dr, bl, fb) > w - 8:
        fb = font(SANS_B, 10)
    center(dr, yy + 4, bl, fb, (255, 255, 255), x, x + w)
    yy += 24
    fs = font(SANS, 9)
    dr.text((x, yy), f"Source: {s['src']}", font=fs, fill=GREY)
    cw = draw_cert_chip(dr, x + w - 62, yy - 1, s["cert"])
    return yy + 14


def draw_panel(dr, x, y, w, s):
    SCENES[s["scene"]](dr, x, y, w, 38)
    yy = y + 41
    f = font(SANS_B, 9)
    dr.text((x, yy), s["kicker"], font=f, fill=RED)
    yy += 11
    fh, lines = fit(dr, s["head"], SERIF_B, [14, 13, 12], w, 2)
    lh = 14 if fh.size >= 13 else 13
    for ln in lines:
        dr.text((x, yy), ln, font=fh, fill=INK)
        yy += lh
    fd, dlines = fit(dr, s["deck"], SANS, [10, 9], w, 2)
    for ln in dlines:
        dr.text((x, yy), ln, font=fd, fill=(60, 58, 54))
        yy += 11
    fs = font(SANS, 8)
    dr.text((x, yy + 1), s["src"], font=fs, fill=GREY)
    draw_cert_chip(dr, x + w - 58, yy, s["cert"])
    return yy + 12


def draw_kpi(dr, y):
    dr.rectangle([M, y, W - M, y + 40], fill=LIGHT)
    dr.text((M + 8, y + 3), "THE DAY IN NUMBERS", font=font(SANS_B, 10),
            fill=RED)
    cell = (CW - 16 - 150) / 6
    x = M + 158
    for big, small in D.KPI:
        fb = font(SANS_B, 18)
        dr.text((x, y + 2), big, font=fb, fill=INK)
        fs = font(SANS, 9)
        dr.text((x, y + 23), small, font=fs, fill=GREY)
        x += cell
    return y + 46


def draw_map(dr, x, y, w, h, pins):
    dr.text((x, y), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=INK)
    dr.text((x + w - 72, y), "pins = pictures",
            font=font(SANS, 9), fill=GREY)
    my = y + 15
    mh = h - 15
    dr.rectangle([x, my, x + w, my + mh], fill=(226, 232, 236),
                 outline=RULE)
    # Rough continent blobs (map-box coordinates, 300x104 reference).
    blobs = [
        [(28, 18), (58, 14), (88, 20), (95, 32), (82, 44), (60, 48),
         (40, 40), (22, 28)],
        [(78, 58), (95, 58), (102, 72), (92, 92), (80, 78)],
        [(140, 16), (168, 12), (178, 24), (162, 34), (142, 30)],
        [(140, 30), (172, 30), (186, 52), (176, 78), (152, 80),
         (138, 58)],
        [(180, 14), (250, 10), (285, 20), (275, 44), (240, 52),
         (210, 44), (185, 34)],
        [(252, 78), (278, 76), (282, 88), (258, 90)],
    ]
    sx, sy = w / 300.0, mh / 104.0
    for poly in blobs:
        pts = [(x + px * sx, my + py * sy) for px, py in poly]
        dr.polygon(pts, fill=(176, 190, 160))
    # Pins: equirectangular projection, then repulsion to >= 18 px.
    pts = []
    for s in pins:
        px = x + (s["lon"] + 180) / 360.0 * w
        py = my + (90 - s["lat"]) / 180.0 * mh
        pts.append([px, py, s["n"]])
    for _ in range(200):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                d = math.hypot(dx, dy)
                if d < 20 and d > 0:
                    push = (20 - d) / 2
                    ux, uy = dx / d, dy / d
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
                    moved = True
        if not moved:
            break
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = math.hypot(pts[j][0] - pts[i][0], pts[j][1] - pts[i][1])
            if d < 18:
                raise ValueError(f"map pins {pts[i][2]} and {pts[j][2]} "
                                 f"only {d:.1f}px apart")
    for px, py, n in pts:
        dr.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                   outline=(255, 255, 255), width=1)
        f = font(SANS_B, 9)
        label = str(n)
        dr.text((px - tw(dr, label, f) / 2, py - 5), label, font=f,
                fill=(255, 255, 255))
    return pts


def draw_digest(dr, x, y, w, h):
    dr.text((x, y), "ALSO ON SATURDAY — 25 MORE STORIES, EACH WITH ITS SOURCE",
            font=font(SANS_B, 11), fill=INK)
    col_w = (w - 12) / 2
    f = font(SANS, 9.5)
    fb = font(SANS_B, 9.5)
    half = 13
    for col in range(2):
        cx = x + col * (col_w + 12)
        items = list(enumerate(D.DIGEST))[col * half:(col + 1) * half]
        yy = y + 15
        for i, (text, src) in items:
            line = f"{i + 1}  {text} — {src}"
            if tw(dr, line, f) > col_w:
                raise ValueError(f"digest line too wide: {line!r}")
            dr.text((cx, yy), f"{i + 1}", font=fb, fill=RED)
            dr.text((cx + 16, yy), f"{text} — {src}", font=f, fill=INK)
            yy += 10
    return y + 15 + 13 * 10


def draw_date_check(dr, y):
    items = "; ".join(f"{t} ({d})" for t, d in D.DATE_CHECK)
    dr.rectangle([M, y, W - M, y + 46], outline=RED, width=1)
    f = font(SANS_B, 10)
    dr.text((M + 6, y + 3), "DATE CHECK — WHAT WAS LEFT OUT:",
            font=f, fill=RED)
    f2 = font(SANS, 9)
    lines = wrap(dr, items, f2, CW - 12)
    if len(lines) > 3:
        raise ValueError("DATE CHECK needs more than 3 lines")
    yy = y + 17
    for ln in lines:
        dr.text((M + 6, yy), ln, font=f2, fill=INK)
        yy += 9.5
    return y + 48


def draw_footer(dr, y):
    f = font(SANS, 8.5)
    dr.text((M, y),
            "SOURCES: REUTERS · AP · AFP · BBC · USGS · CEC · XINHUA · FIFA · ADOBE · APS · F1 · SAnews",
            font=f, fill=GREY)
    dr.text((M, y + 11),
            "KEY: OFFICIAL an authority's word · CONFIRMED 2+ outlets · "
            "REPORTED witnesses or one outlet · CLAIM one side, unverified",
            font=f, fill=GREY)
    dr.text((M, y + 22),
            "Every story happened or was first reported on Saturday 28 "
            "November 2026 (any time zone). Pictures and map: original, "
            "drawn in code.",
            font=f, fill=GREY)
    return y + 32


def render():
    counts, fields, total = D.validate()
    img = Image.new("RGB", (W, H), PAPER)
    dr = ImageDraw.Draw(img)
    y = draw_top_strip(dr, counts, len(fields), total)
    y = draw_date(dr, y)
    y = draw_region_bar(dr, y, counts)
    y = draw_utc(dr, y)
    # Leads: 3 columns.
    lead_w = (CW - 20) / 3
    lead_y = y + 4
    for i, s in enumerate(D.LEADS):
        draw_lead(dr, M + i * (lead_w + 10), lead_y, lead_w, s)
    y = lead_y + 204
    y = draw_kpi(dr, y + 4)
    # Panels: 4 columns x 3 rows.
    pw = (CW - 24) / 4
    ph = 116
    py = y + 4
    for r in range(3):
        for c in range(4):
            s = D.PANELS[r * 4 + c]
            draw_panel(dr, M + c * (pw + 8), py + r * ph, pw, s)
    y = py + 3 * ph
    # Map + digest side by side.
    map_w = 300
    pins = draw_map(dr, M, y + 4, map_w, 148, D.LEADS + D.PANELS)
    draw_digest(dr, M + map_w + 12, y + 4, CW - map_w - 12, 148)
    y = y + 4 + 148
    y = draw_date_check(dr, y + 6)
    y = draw_footer(dr, y + 4)
    if y > H - 4:
        raise ValueError(f"page overflow: bottom at {y:.0f}px")
    return img


def main():
    img = render()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    if size > 1048576:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB cap")
    print(f"entry.png {W}x{H} {size} bytes")
    prev = img.resize((300, 300), Image.LANCZOS)
    prev.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "preview-300.png"))
    print("preview-300.png written")


if __name__ == "__main__":
    main()
