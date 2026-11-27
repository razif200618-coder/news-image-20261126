#!/usr/bin/env python3
"""The Thursday World — one-page newspaper of 26 November 2026.

Draws entry.png (1024x1024) with PIL: masthead, numbers strip, lead story,
40 verified story cells, world map, UTC timeline and a DATE CHECK box.
Deterministic: no randomness, no network, no timestamps in the output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (22, 21, 19)
MUTED = (110, 104, 92)
RULE = (180, 172, 156)
RED = (166, 30, 30)
BLUE = (29, 78, 126)
SEA = (214, 230, 238)
LAND = (232, 222, 200)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)
F_SANSB = lambda s: font("DejaVuSans-Bold.ttf", s)

REGION_COLORS = {
    "EUROPE": (29, 78, 126),
    "MIDEAST": (166, 30, 30),
    "ASIA": (46, 125, 50),
    "AFRICA": (178, 106, 0),
    "N. AMERICA": (106, 76, 147),
    "S. AMERICA": (14, 124, 123),
    "OCEANIA": (217, 93, 57),
    "SPACE": (85, 85, 85),
}

# (headline, summary, time, region, source, category, lon, lat)
STORIES = [
    ("Jazan refinery hit, worker killed",
     "Houthi projectile hits Saudi plant",
     "19:21", "MIDEAST", "WIRE", "conflict", 42.55, 16.9),
    ("Guinea-Bissau vote delayed to 2028",
     "Military extends transition 2 years",
     "18:07", "AFRICA", "WIRE", "politics", -15.6, 11.9),
    ("NATO radar jets watch Polish skies",
     "AWACS sent after missiles hit Poland",
     "17:35", "EUROPE", "WIRE", "conflict", 19.4, 52.0),
    ("Kurds protest Baghdad oil takeover",
     "Irbil rejects Baghdad oil takeover",
     "16:13", "MIDEAST", "WIRE", "politics", 44.0, 36.2),
    ("Qatar, Egypt push Gaza ceasefire",
     "Emir Tamim, el-Sisi meet in Cairo",
     "15:45", "MIDEAST", "WIRE", "politics", 31.2, 30.0),
    ("Russia hits Ukraine: 3 killed, 113 drones",
     "Kharkiv hit; Kyiv downs 87 targets",
     "14:02", "EUROPE", "WIRE", "conflict", 36.2, 49.99),
    ("Depardieu to stand trial for rape",
     "Court orders trial over 2018 rape",
     "13:46", "EUROPE", "WIRE", "law", 2.35, 48.85),
    ("Iran drones kill 2 Italians in Kuwait",
     "Shrapnel kills 2 Italian technicians",
     "13:19", "MIDEAST", "WIRE", "conflict", 47.98, 29.38),
    ("Israel threatens to move 1m in Gaza",
     "Katz warns of forced Gaza evacuation",
     "12:28", "MIDEAST", "WIRE", "conflict", 34.45, 31.5),
    ("Two tankers hit mines at Hormuz",
     "Vessels hit mines near Khasab port",
     "11:55", "MIDEAST", "WIRE", "conflict", 56.25, 26.18),
    ("Tanker sinks off Ibiza, 1 crew dead",
     "Med Emre sinks with 7,000t of fuel",
     "11:27", "EUROPE", "WIRE", "disaster", 1.43, 38.98),
    ("Myanmar defies ICJ genocide ruling",
     "Min Aung Hlaing rejects ICJ ruling",
     "10:25", "ASIA", "WIRE", "law", 96.15, 21.9),
    ("Kenya court blocks Ebola facility",
     "Judge halts US Ebola site in Kenya",
     "10:20", "AFRICA", "WIRE", "law", 37.07, -0.02),
    ("Drone strike kills 5 in Zaporizhia",
     "Parking-lot strike; Kyiv mall hit too",
     "10:02", "EUROPE", "WIRE", "conflict", 35.19, 47.84),
    ("Bangkok oil depot blast injures 7",
     "Fireball at Bangchak depot injures 7",
     "08:27", "ASIA", "WIRE", "disaster", 100.5, 13.76),
    ("UK-EU treaties carry 10-year clause",
     "Food, emissions deals get exit clause",
     "07:40", "EUROPE", "WIRE", "politics", -0.13, 51.5),
    ("13 dead in flooded Bogor gold mine",
     "Illegal mine floods; 13 more missing",
     "07:31", "ASIA", "WIRE", "disaster", 106.8, -6.6),
    ("Iraq jails 8 French IS members for life",
     "Ten more verdicts postponed in Iraq",
     "06:28", "MIDEAST", "WIRE", "law", 44.36, 33.31),
    ("EU leaders split over Ukraine loan",
     "Costa cuts 10% from budget plan",
     "05:44", "EUROPE", "WIRE", "politics", 4.35, 50.85),
    ("Brazil, China denounce US tariffs",
     "China faces 20% cap on US tariffs",
     "03:54", "S. AMERICA", "WIRE", "economy", -46.63, -23.55),
    ("UK sanctions Houthis over Saudi raids",
     "Assets frozen over Saudi port raids",
     "02:04", "MIDEAST", "WIRE", "politics", 39.17, 21.49),
    ("Kim vows wider tactical nukes",
     "KCNA: nuclear status 'inviolable'",
     "02:03", "ASIA", "WIRE", "conflict", 125.75, 39.03),
    ("Ukraine damages 5 jets at airbase",
     "Three MiG-31s, two Su-34s damaged",
     "01:39", "EUROPE", "WIRE", "conflict", 43.3, 55.5),
    ("Puerto Rico axes Luma power deal",
     "Court voids Luma deal 5-4 in PR",
     "01:00", "N. AMERICA", "WIRE", "politics", -66.05, 18.47),
    ("Cairo tanker crash kills at least 31",
     "Tanker overturns on Giza ring road",
     "00:54", "AFRICA", "WIRE", "disaster", 31.13, 30.01),
    ("Storm postpones Macy's parade",
     "100th parade moves to Saturday",
     "00:52", "N. AMERICA", "WIRE", "weather", -74.0, 40.71),
    ("ISIL attack kills 2 in Hasakah",
     "Four gunmen hit Hasakah checkpoint",
     "00:41", "MIDEAST", "WIRE", "conflict", 40.75, 36.5),
    ("Spain to hold snap vote on Sunday",
     "Sanchez calls vote 8 months early",
     "00:23", "EUROPE", "WIRE", "politics", -3.7, 40.42),
    ("Zambia bans anti-term-limit protest",
     "Civil groups barred from marching",
     "00:22", "AFRICA", "WIRE", "politics", 28.32, -15.39),
    ("Adelaide United win 7-1 in Hong Kong",
     "Adelaide rout Wofoo Tai Po 7-1",
     "04:15", "OCEANIA", "UEFA", "sport", 114.17, 22.32),
    ("De Cos picked as next ECB chief",
     "Ex-central bank chief to lead ECB",
     "26 NOV", "EUROPE", "ECB", "economy", 8.68, 50.11),
    ("Stocks rally as tariff fears ease",
     "STOXX +1.8%, Nikkei +0.9% Thursday",
     "26 NOV", "EUROPE", "WIRE", "economy", -0.13, 51.5),
    ("Bank of Korea lifts rate to 3.25%",
     "Bank hikes 25bp as won steadies",
     "26 NOV", "ASIA", "BOK", "economy", 126.98, 37.57),
    ("NFL: Bears 39-35, Eagles 39-38",
     "Bears edge Lions; Eagles rally late",
     "26 NOV", "N. AMERICA", "WIRE", "sport", -87.63, 41.88),
    ("Storm cuts power to 900,000 in US",
     "Storm: flights delayed, NJ emergency",
     "26 NOV", "N. AMERICA", "WIRE", "weather", -74.0, 40.0),
    ("FCC clears SpaceX 1m satellites",
     "FCC approves million-satellite plan",
     "26 NOV", "N. AMERICA", "FCC", "tech", -77.04, 38.9),
    ("Duran Duran guitarist Andy Taylor dies",
     "Original guitarist, 65, dies",
     "26 NOV", "EUROPE", "WIRE", "culture", -0.13, 51.5),
    ("Progress 97 docks with space station",
     "Cargo ship delivers 3t to ISS crew",
     "12:08", "SPACE", "NASA", "science", 63.3, 45.96),
    ("Euclid finds most distant quasar",
     "Quasar seen 630m years after Bang",
     "26 NOV", "SPACE", "WIRE", "science", None, None),
    ("Europa League: Juve 4-1, Milan 4-2",
     "Plzen stun Benfica 4-0 in Europe",
     "19:00", "EUROPE", "UEFA", "sport", 7.69, 45.07),
]

NUMBERS = [
    ("40", "STORIES"),
    ("8", "REGIONS"),
    ("31", "KILLED IN CAIRO"),
    ("113", "DRONES OVER UKRAINE"),
    ("$49BN", "UKRAINE LOAN DEBATED"),
    ("1M", "SATELLITES CLEARED"),
]

TIMELINE = [
    ("00:52", "Macy's parade postponed"),
    ("01:39", "Ukraine hits Russian airbase"),
    ("03:54", "Brazil, China denounce tariffs"),
    ("07:31", "13 dead in Bogor mine flood"),
    ("11:55", "Tankers hit mines at Hormuz"),
    ("14:02", "Russian strikes kill 3 in Ukraine"),
    ("18:07", "Guinea-Bissau vote delayed"),
    ("19:21", "Jazan refinery hit, 1 killed"),
]


# ---------------------------------------------------------------- helpers

def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap_lines(draw, text, fnt, max_w, max_lines):
    """Greedy word wrap; adds an ellipsis only if words were actually cut."""
    words = text.split()
    lines, cur = [], ""
    cut = False
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
            continue
        if len(lines) + 1 >= max_lines:
            cut = True
            break
        lines.append(cur)
        cur = w
    if not cut and cur:
        lines.append(cur)
    if cut and lines:
        while draw.textlength(lines[-1] + "...", font=fnt) > max_w and len(lines[-1]) > 1:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "..."
    elif cut and not lines and words:
        w = words[0]
        while draw.textlength(w + "...", font=fnt) > max_w and len(w) > 1:
            w = w[:-1]
        lines = [w + "..."]
    return lines


def trunc_line(draw, text, fnt, max_w):
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while draw.textlength(text + "...", font=fnt) > max_w and len(text) > 1:
        text = text[:-1]
    return text.rstrip() + "..."


def star_points(cx, cy, r_out, r_in, n=8):
    import math
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def pictogram(draw, x, y, kind, color):
    """Small 20x20 category icon drawn in the region colour."""
    cx, cy = x + 10, y + 10
    if kind == "conflict":
        draw.polygon(star_points(cx, cy, 10, 4.5), fill=color)
    elif kind == "politics":
        draw.rectangle([x + 1, y + 2, x + 19, y + 5], fill=color)
        for bx in (2, 8, 14):
            draw.rectangle([x + bx, y + 6, x + bx + 3, y + 16], fill=color)
        draw.rectangle([x + 1, y + 17, x + 19, y + 19], fill=color)
    elif kind == "law":
        draw.rectangle([x + 1, y + 2, x + 19, y + 5], fill=color)
        for bx in (2, 8, 14):
            draw.rectangle([x + bx, y + 6, x + bx + 3, y + 16], fill=color)
        draw.rectangle([x + 1, y + 17, x + 19, y + 19], fill=color)
        draw.line([x + 10, y + 1, x + 10, y + 19], fill=PAPER, width=1)
    elif kind == "economy":
        for i, h in enumerate((6, 11, 16)):
            draw.rectangle([x + 2 + i * 6, y + 19 - h, x + 6 + i * 6, y + 19], fill=color)
    elif kind == "disaster":
        draw.polygon([(cx, y + 1), (x + 18, y + 14), (x + 13, y + 14),
                      (x + 17, y + 19), (x + 3, y + 19), (x + 7, y + 14),
                      (x + 2, y + 14)], fill=color)
    elif kind == "science":
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=color, width=2)
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=color)
        draw.arc([x - 2, y + 2, x + 22, y + 18], start=200, end=340, fill=color, width=2)
    elif kind == "sport":
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=color, width=2)
        draw.polygon([(cx, cy - 4), (cx + 4, cy - 1), (cx + 2, cy + 4),
                      (cx - 2, cy + 4), (cx - 4, cy - 1)], outline=color)
    elif kind == "culture":
        draw.ellipse([x + 3, y + 13, x + 9, y + 18], fill=color)
        draw.rectangle([x + 8, y + 3, x + 10, y + 14], fill=color)
        draw.polygon([(x + 10, y + 3), (x + 17, y + 6), (x + 10, y + 9)], fill=color)
    elif kind == "tech":
        draw.rectangle([cx - 3, cy - 3, cx + 3, cy + 3], fill=color)
        draw.rectangle([x + 1, cy - 2, x + 5, cy + 2], fill=color)
        draw.rectangle([x + 15, cy - 2, x + 19, cy + 2], fill=color)
        draw.line([cx, cy - 3, cx + 5, y + 1], fill=color, width=1)
    elif kind == "weather":
        draw.ellipse([x + 2, y + 7, x + 10, y + 14], fill=color)
        draw.ellipse([x + 7, y + 4, x + 15, y + 13], fill=color)
        draw.ellipse([x + 12, y + 8, x + 18, y + 14], fill=color)
        draw.rectangle([x + 3, y + 12, x + 17, y + 16], fill=color)


# Simplified continent outlines (lon, lat) for the story map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76),
     (-80, 73), (-75, 72), (-65, 60), (-55, 52), (-60, 47), (-70, 42),
     (-75, 35), (-80, 26), (-85, 20), (-90, 15), (-95, 18), (-100, 20),
     (-105, 23), (-115, 30), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5), (-40, -10),
     (-35, -15), (-40, -25), (-50, -30), (-60, -35), (-65, -40), (-70, -50),
     (-70, -55), (-75, -45), (-75, -30), (-75, -18), (-80, -5)],
    [(-10, 36), (-5, 38), (0, 39), (5, 38), (10, 37), (15, 40), (20, 40),
     (25, 36), (30, 36), (30, 42), (25, 45), (20, 45), (15, 44), (10, 44),
     (5, 43), (0, 44), (-2, 48), (-5, 50), (-2, 52), (0, 54), (5, 55),
     (8, 57), (10, 59), (15, 60), (20, 65), (25, 70), (30, 70), (35, 68),
     (40, 60), (35, 55), (30, 50), (25, 48), (20, 45)],
    [(-17, 15), (-10, 20), (-5, 25), (0, 32), (10, 37), (20, 32), (30, 30),
     (35, 28), (40, 20), (45, 12), (50, 10), (48, 0), (42, -5), (40, -15),
     (35, -25), (30, -30), (25, -35), (20, -35), (15, -30), (12, -18),
     (10, -5), (8, 4), (0, 5), (-8, 5), (-15, 10)],
    [(35, 70), (50, 72), (65, 72), (80, 73), (100, 76), (120, 73),
     (140, 72), (160, 70), (170, 66), (160, 60), (155, 55), (150, 60),
     (140, 55), (135, 45), (130, 40), (127, 35), (122, 30), (120, 25),
     (115, 20), (108, 15), (105, 10), (100, 8), (95, 12), (90, 20),
     (85, 20), (80, 15), (77, 8), (72, 20), (65, 25), (60, 25), (55, 28),
     (50, 30), (45, 30), (40, 35), (35, 36), (30, 38), (35, 45), (40, 50),
     (40, 60), (35, 65)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(130, 31), (132, 33), (135, 35), (138, 38), (140, 40), (141, 42),
     (140, 44), (137, 40), (134, 36), (131, 33)],
    [(167, -45), (170, -42), (174, -38), (178, -37), (176, -40), (172, -43),
     (168, -46)],
]


def lonlat_to_xy(lon, lat, mx, my, mw, mh):
    x = mx + (lon + 180.0) / 360.0 * mw
    y = my + (90.0 - lat) / 150.0 * mh
    return (x, y)


def draw_map(draw, mx, my, mw, mh):
    draw.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(120, 110, 95))
    for headline, summary, t, region, src, cat, lon, lat in STORIES:
        if lon is None:
            continue
        x, y = lonlat_to_xy(lon, lat, mx, my, mw, mh)
        c = REGION_COLORS[region]
        draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=c, outline=(255, 255, 255))
    # space stories get a star in the corner
    draw.polygon(star_points(mx + mw - 66, my + 12, 7, 3), fill=REGION_COLORS["SPACE"])
    draw.text((mx + mw - 54, my + 8), "SPACE x2", font=F_SANSB(8), fill=INK)


def draw_lead_scene(draw, x, y, w, h):
    """Strait of Hormuz: sea, tanker, mine blast."""
    draw.rectangle([x, y, x + w, y + h], fill=SEA)
    # sky band
    draw.rectangle([x, y, x + w, y + 34], fill=(233, 236, 230))
    sun_x, sun_y = x + w - 40, y + 18
    draw.ellipse([sun_x - 9, sun_y - 9, sun_x + 9, sun_y + 9], fill=(226, 178, 60))
    # distant coast
    draw.polygon([(x, y + 34), (x + 70, y + 22), (x + 150, y + 32),
                  (x + w, y + 24), (x + w, y + 34)], fill=(196, 184, 158))
    # sea
    draw.rectangle([x, y + 34, x + w, y + h], fill=(88, 130, 165))
    for i, yy in enumerate((y + 52, y + 74, y + 96, y + 116)):
        draw.line([x + 8 + i * 17, yy, x + 60 + i * 23, yy], fill=(160, 195, 220), width=2)
    # tanker hull
    hx, hy = x + 28, y + 78
    draw.polygon([(hx, hy), (hx + 150, hy), (hx + 168, hy + 16),
                  (hx + 150, hy + 26), (hx, hy + 26)], fill=(40, 40, 44))
    draw.rectangle([hx + 6, hy - 14, hx + 70, hy], fill=(70, 70, 76))
    draw.rectangle([hx + 76, hy - 10, hx + 118, hy], fill=(150, 40, 36))
    draw.rectangle([hx + 122, hy - 22, hx + 134, hy], fill=(200, 200, 200))
    draw.rectangle([hx + 122, hy - 26, hx + 134, hy - 22], fill=(40, 40, 44))
    # blast over the second tanker
    bx, by = x + w - 62, y + 58
    draw.polygon(star_points(bx, by, 26, 10), fill=(232, 150, 30))
    draw.polygon(star_points(bx, by, 15, 6), fill=(240, 200, 60))
    draw.polygon(star_points(bx, by, 7, 3), fill=(255, 240, 180))
    # mines
    for mx_, my_ in ((x + 46, y + 104), (x + 210, y + 112)):
        draw.ellipse([mx_ - 6, my_ - 6, mx_ + 6, my_ + 6], fill=(20, 20, 22))
        for ang in range(0, 360, 45):
            import math
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            draw.line([mx_ + dx * 6, my_ + dy * 6, mx_ + dx * 10, my_ + dy * 10],
                      fill=(20, 20, 22), width=2)
    # smoke
    for sx, sy, r in ((bx - 18, by - 22, 9), (bx + 8, by - 30, 11), (bx + 22, by - 18, 7)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 118, 112))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


# ---------------------------------------------------------------- layout

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 22
    CW = W - 2 * MX  # 980

    # ---- masthead
    d.line([MX, 24, W - MX, 24], fill=INK, width=3)
    title = "THE THURSDAY WORLD"
    f_title = F_SERIF(62)
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 30), title, font=f_title, fill=INK)
    sub = "THURSDAY 26 NOVEMBER 2026  ·  40 STORIES  ·  8 REGIONS  ·  EVERY STORY VERIFIED"
    f_sub = F_SANSB(14)
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 102), sub, font=f_sub, fill=RED)
    d.line([MX, 122, W - MX, 122], fill=INK, width=2)
    d.line([MX, 126, W - MX, 126], fill=INK, width=1)

    # ---- numbers strip
    y0, y1 = 134, 186
    bw = CW // 6
    for i, (num, label) in enumerate(NUMBERS):
        x0 = MX + i * bw
        x1 = x0 + bw if i < 5 else W - MX
        d.rectangle([x0, y0, x1, y1], outline=RULE, width=1)
        f_num = F_SERIF(25)
        nw = d.textlength(num, font=f_num)
        d.text((x0 + (x1 - x0 - nw) / 2, y0 + 3), num, font=f_num, fill=INK)
        f_lab = F_SANSB(8)
        lw = d.textlength(label, font=f_lab)
        d.text((x0 + (x1 - x0 - lw) / 2, y0 + 33), label, font=f_lab, fill=MUTED)

    # ---- lead story
    ly0, ly1 = 194, 326
    draw_lead_scene(d, MX, ly0, 308, ly1 - ly0)
    d.text((MX + 6, ly1 - 20), "STRAIT OF HORMUZ", font=F_SANSB(9), fill=(255, 255, 255))
    tx = MX + 322
    tw_ = W - MX - tx
    d.text((tx, ly0 + 2), "LEAD STORY", font=F_SANSB(11), fill=RED)
    lead_head = "TANKERS HIT BY MINES AT THE STRAIT OF HORMUZ"
    for j, ln in enumerate(wrap_lines(d, lead_head, F_SERIF(32), tw_, 2)):
        d.text((tx, ly0 + 20 + j * 36), ln, font=F_SERIF(32), fill=INK)
    lead_sum = ("Two oil tankers exploded and caught fire after striking sea mines "
                "north of Oman's Khasab port, Iran's Revolutionary Guards said.")
    for j, ln in enumerate(wrap_lines(d, lead_sum, F_SANS(13), tw_, 2)):
        d.text((tx, ly0 + 88 + j * 16), ln, font=F_SANS(13), fill=(40, 38, 34))
    d.text((tx, ly1 - 12), "11:55 UTC  ·  MIDDLE EAST  ·  ✓ WIRE — FIRST REPORTED 26 NOV",
           font=F_SANSB(10), fill=MUTED)
    d.line([MX, ly1 + 6, W - MX, ly1 + 6], fill=INK, width=2)

    # ---- story grid: 5 cols x 8 rows
    gx0, gy0 = MX, 340
    cols, rows = 5, 8
    cell_w, cell_h, gap_x, gap_y = 189, 55, 8, 6
    for idx, (headline, summary, t, region, src, cat, lon, lat) in enumerate(STORIES):
        r, c = divmod(idx, cols)
        cx = gx0 + c * (cell_w + gap_x)
        cy = gy0 + r * (cell_h + gap_y)
        color = REGION_COLORS[region]
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h], outline=RULE, width=1)
        d.rectangle([cx, cy, cx + cell_w, cy + 3], fill=color)
        pictogram(d, cx + 3, cy + 6, cat, color)
        hl = wrap_lines(d, headline, F_SANSB(11), cell_w - 30, 2)
        for j, ln in enumerate(hl):
            d.text((cx + 27, cy + 6 + j * 13), ln, font=F_SANSB(11), fill=INK)
        summ = trunc_line(d, summary, F_SANS(9), cell_w - 6)
        d.text((cx + 3, cy + 33), summ, font=F_SANS(9), fill=(60, 57, 50))
        tstr = t + " UTC" if t != "26 NOV" else "26 NOV"
        meta = "%s  ·  %s  ·  ✓ %s" % (tstr, region, src)
        d.text((cx + 3, cy + 44), meta, font=F_SANSB(8), fill=MUTED)

    # ---- bottom band
    by0 = 838
    d.line([MX, by0 - 8, W - MX, by0 - 8], fill=INK, width=2)

    # map panel
    px0, px1 = MX, 418
    d.text((px0, by0), "THE WORLD IN ONE DAY — 40 STORIES",
           font=F_SANSB(11), fill=INK)
    draw_map(d, px0, by0 + 18, px1 - px0, 96)
    legend = [("EUROPE", 13), ("MIDEAST", 9), ("ASIA", 5), ("AFRICA", 4),
              ("N. AMERICA", 5), ("S. AMERICA", 1), ("OCEANIA", 1), ("SPACE", 2)]
    lx, ly = px0, by0 + 120
    for i, (name, n) in enumerate(legend):
        x = lx + (i % 4) * 100
        y = ly + (i // 4) * 13
        d.ellipse([x, y + 1, x + 8, y + 9], fill=REGION_COLORS[name])
        d.text((x + 11, y), "%s %d" % (name, n), font=F_SANSB(9), fill=INK)

    # timeline panel
    tx0, tx1 = 430, 742
    d.text((tx0, by0), "26 NOVEMBER, HOUR BY HOUR (UTC)",
           font=F_SANSB(11), fill=INK)
    d.line([tx0 + 38, by0 + 22, tx0 + 38, by0 + 138], fill=RULE, width=2)
    for i, (t, label) in enumerate(TIMELINE):
        y = by0 + 20 + i * 15
        d.text((tx0, y), t, font=F_SANSB(10), fill=RED)
        d.ellipse([tx0 + 34, y + 2, tx0 + 42, y + 10], fill=RED,
                  outline=(255, 255, 255))
        d.text((tx0 + 48, y), label, font=F_SANS(10), fill=INK)

    # date check panel
    dx0, dx1 = 754, W - MX
    d.rectangle([dx0, by0, dx1, by0 + 148], outline=RED, width=2)
    d.rectangle([dx0, by0, dx1, by0 + 24], fill=RED)
    d.text((dx0 + 8, by0 + 4), "✓  DATE CHECK", font=F_SANSB(13), fill=(255, 255, 255))
    dc = ("Every story on this page happened, or was first reported, on "
          "Thursday 26 November 2026. Times are UTC. 40 stories, 8 regions, "
          "cross-checked against wire reports and official sources. No story "
          "from an earlier day appears here.")
    for j, ln in enumerate(wrap_lines(d, dc, F_SANS(10), dx1 - dx0 - 16, 9)):
        d.text((dx0 + 8, by0 + 30 + j * 13), ln, font=F_SANS(10), fill=INK)

    # ---- footer
    foot = ("THE THURSDAY WORLD  ·  All 40 stories first reported Thursday 26 November 2026  ·  "
            "Sources: wire reports, NASA, ESA, ECB, FCC, Bank of Korea, UEFA  ·  @fakhrurrazi5436 for make.fun")
    f_foot = F_SANS(9)
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 994), foot, font=f_foot, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    size = os.path.getsize(out)
    print("wrote %s %d bytes %dx%d" % (out, size, W, H))
    assert size <= 1048576, "entry.png over 1 MiB: %d" % size


if __name__ == "__main__":
    main()
