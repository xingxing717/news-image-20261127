# render.py — "The World in One Page": Friday 27 November 2026.
# Pure Pillow drawing, no photos, no network. Deterministic output.
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")

def F(path, size):
    return ImageFont.truetype(path, size)

f_title = F(SERIF_B, 34)
f_date = F(SANS_B, 19)
f_kicker = F(SANS_B, 12)
f_section = F(SANS_B, 13)
f_region = F(SANS_B, 12)
f_head = F(SANS_B, 14)
f_body = F(SANS, 11)
f_body_b = F(SANS_B, 11)
f_small = F(SANS, 10)
f_small_b = F(SANS_B, 10)
f_num = F(SANS_B, 20)
f_num_lab = F(SANS, 10)
f_tag = F(SANS_B, 9)
f_foot = F(SANS, 10)

INK = (26, 32, 44)
PAPER = (247, 243, 234)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
GOLD = (198, 142, 26)
TEAL = (14, 110, 110)
SEA = (214, 230, 240)
LAND = (196, 205, 176)
LAND2 = (222, 206, 160)
GREY = (90, 96, 104)
LINE = (180, 175, 160)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, font, x, y, max_w, lh, color=INK):
    for ln in wrap(text, font, max_w):
        d.text((x, y), ln, font=font, fill=color)
        y += lh
    return y

def tag_chip(x, y, tag):
    # tag: C green, R amber, CL red
    col = {"C": (34, 120, 60), "R": (176, 120, 10), "CL": (178, 34, 34)}[tag]
    w = 20 if tag != "CL" else 26
    d.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=col)
    d.text((x + w / 2, y + 1), tag, font=f_tag, fill=(255, 255, 255),
           anchor="ma")
    return w + 4

def story(x, y, max_w, text, tag):
    tw = tag_chip(x, y, tag)
    return para(text, f_body, x + tw, y, max_w - tw, 14)

# ---------------- masthead ----------------
d.rectangle([0, 0, W, 74], fill=NAVY)
d.text((16, 8), "THE WORLD IN ONE PAGE", font=f_title, fill=(250, 246, 236))
d.text((16, 48), "FRIDAY 27 NOVEMBER 2026  ·  THE DAY'S NEWS, IN ONE IMAGE",
       font=f_date, fill=(232, 196, 110))
d.text((W - 16, 12), "46 STORIES", font=f_kicker, fill=(255, 255, 255), anchor="ra")
d.text((W - 16, 32), "8 REGIONS", font=f_kicker, fill=(255, 255, 255), anchor="ra")
d.text((W - 16, 52), "ALL DATED 27 NOV", font=f_kicker, fill=(232, 196, 110), anchor="ra")
d.rectangle([0, 74, W, 78], fill=RED)

# ---------------- UTC timeline ----------------
ty = 84
d.text((16, ty), "THE DAY IN UTC", font=f_section, fill=RED)
d.line([16, ty + 22, W - 16, ty + 22], fill=LINE, width=2)
TL = [
    ("09:38", "PARIS — Depardieu ordered to stand trial"),
    ("12:10", "WASHINGTON — USAF's Cloud One platform breached"),
    ("14:29", "LONDON — UK pensions dept hit by cyber attack"),
    ("14:57", "OTTAWA — Court upholds Quebec symbols law"),
    ("15:22", "WELLINGTON — NZ election ends deadlocked"),
    ("16:42", "WASHINGTON — US trade deficit widens"),
]
cw = (W - 32) / 6
for i, (t, ev) in enumerate(TL):
    x = 16 + i * cw
    d.ellipse([x + 4, ty + 18, x + 12, ty + 26], fill=RED)
    d.text((x + 8, ty + 30), t, font=f_small_b, fill=RED)
    para(ev, f_small, x + 2, ty + 44, cw - 10, 12)

# ---------------- map + numbers ----------------
my0, my1 = 156, 246
d.rectangle([8, my0, 640, my1], outline=LINE, width=1, fill=SEA)
d.text((16, my0 + 4), "WHERE IT HAPPENED", font=f_small_b, fill=NAVY)

def proj(lon, lat):
    x = 16 + (lon + 170) / 360.0 * 608
    y = my0 + 22 + (75 - lat) / 130.0 * (my1 - my0 - 28)
    return (x, y)

CONTINENTS = [
    ([(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-55, 60),
      (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
      (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-140, 60), (-165, 60)], LAND),
    ([(-80, 10), (-60, 10), (-35, -5), (-40, -20), (-55, -35), (-70, -55),
      (-75, -40), (-80, -20), (-80, 0)], LAND2),
    ([(-10, 36), (-2, 44), (-5, 50), (0, 58), (10, 58), (18, 56), (28, 60),
      (30, 70), (40, 68), (45, 60), (30, 45), (20, 40), (10, 38), (0, 36)], LAND),
    ([(-17, 15), (-10, 30), (10, 37), (20, 32), (32, 31), (43, 12), (51, 11),
      (48, -1), (40, -15), (35, -28), (20, -35), (12, -18), (8, 4), (-8, 5)], LAND2),
    ([(45, 60), (60, 70), (100, 77), (140, 72), (170, 66), (180, 60),
      (162, 55), (155, 45), (140, 38), (128, 33), (122, 28), (110, 20),
      (105, 8), (98, 10), (92, 16), (85, 20), (78, 8), (72, 20), (58, 25),
      (52, 28), (48, 30), (42, 38), (40, 45)], LAND),
    ([(113, -22), (130, -12), (142, -11), (150, -22), (153, -27), (146, -39),
      (140, -38), (130, -32), (115, -35), (113, -26)], LAND2),
]
for poly, col in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=col, outline=(120, 118, 100))
DOTS = [(48, 29), (34, 31), (4, 50), (30, 50), (0, 51), (-77, 39), (-75, 45),
        (-99, 19), (-48, -16), (15, -4), (37, -1), (77, 28), (116, 40),
        (139, 35), (114, 22), (174, -41), (149, -35), (-4, 40), (2, 49)]
for lo, la in DOTS:
    x, y = proj(lo, la)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=RED, outline=(255, 255, 255))

# numbers panel: one single-line row per stat
nx0, nx1 = 648, 1016
d.rectangle([nx0, my0, nx1, my1], outline=LINE, width=1, fill=(255, 255, 255))
d.text((nx0 + 8, my0 + 4), "THE DAY IN NUMBERS", font=f_small_b, fill=RED)
NUMS = [
    ("900,000+", "US homes lost power in the Thanksgiving storm"),
    ("12,021", "Ebola cases in Congo — 5,904 dead"),
    ("155", "Russian drones fired at Ukraine overnight"),
    ("$97.71", "Brent crude — first weekly rise in 4 weeks"),
    ("65 / 130", "NZ coalition seats — one short of a majority"),
    ("€45bn", "Ukraine loan stalled at the EU summit"),
]
for i, (n, lab) in enumerate(NUMS):
    y = my0 + 18 + i * 12
    d.text((nx0 + 8, y), n, font=F(SANS_B, 10), fill=NAVY)
    nw = F(SANS_B, 10).getlength(n)
    d.text((nx0 + 12 + nw, y), lab, font=f_num_lab, fill=INK)

# ---------------- three big stories ----------------
by0 = 250
d.text((16, by0), "THE THREE BIGGEST STORIES", font=f_section, fill=RED)
by = by0 + 20
BW = 322
BIG = [
    ("KUWAIT", "Two Italians killed in Kuwait drone strike",
     "Italy and Kuwait blame Iran; Tehran denies it.",
     "drone"),
    ("UNITED STATES", "Thanksgiving storm blacks out 900,000+",
     "Power cut on the East Coast; Macy's parade moves to Saturday.",
     "storm"),
    ("BRUSSELS", "EU summit ends with no budget deal",
     "No deal on the 2028–34 budget; the €45bn loan waits till December.",
     "eu"),
]
for i, (kicker, head, body, kind) in enumerate(BIG):
    x = 8 + i * (BW + 8)
    d.rectangle([x, by, x + BW, by + 76], outline=LINE, width=1, fill=(255, 255, 255))
    # flat vector illustration, left
    ix, iy = x + 8, by + 6
    if kind == "drone":
        d.rectangle([ix, iy + 34, ix + 64, iy + 44], fill=(120, 128, 140))
        d.polygon([(ix + 8, iy + 34), (ix + 32, iy + 12), (ix + 56, iy + 34)], fill=(90, 96, 108))
        d.ellipse([ix + 2, iy + 8, ix + 14, iy + 14], fill=NAVY)
        d.ellipse([ix + 50, iy + 8, ix + 62, iy + 14], fill=NAVY)
        d.line([ix + 8, iy + 11, ix + 56, iy + 11], fill=NAVY, width=2)
        d.rectangle([ix + 22, iy + 46, ix + 42, iy + 58], fill=RED)
    elif kind == "storm":
        d.ellipse([ix + 6, iy + 18, ix + 34, iy + 40], fill=(70, 80, 100))
        d.ellipse([ix + 26, iy + 10, ix + 56, iy + 34], fill=(90, 100, 120))
        d.polygon([(ix + 30, iy + 36), (ix + 22, iy + 56), (ix + 32, iy + 56),
                   (ix + 26, iy + 70), (ix + 40, iy + 40)], fill=GOLD)
        d.line([ix + 10, iy + 58, ix + 10, iy + 66], fill=TEAL, width=2)
        d.line([ix + 22, iy + 62, ix + 22, iy + 70], fill=TEAL, width=2)
        d.line([ix + 48, iy + 58, ix + 48, iy + 66], fill=TEAL, width=2)
    else:  # eu
        d.ellipse([ix + 8, iy + 6, ix + 58, iy + 56], outline=GOLD, width=3)
        for a in range(12):
            import math
            ang = math.pi * 2 * a / 12 - math.pi / 2
            sx = ix + 33 + int(21 * math.cos(ang))
            sy = iy + 31 + int(21 * math.sin(ang))
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=GOLD)
        d.text((ix + 33, iy + 31), "€", font=F(SANS_B, 22), fill=NAVY, anchor="mm")
    tx = x + 80
    d.text((tx, by + 6), kicker, font=f_small_b, fill=RED)
    yy = para(head, f_head, tx, by + 19, BW - 88, 15)
    yy2 = para(body, f_body, tx, yy + 1, BW - 88, 12)
    if yy2 > by + 76:
        print("BIG OVERFLOW:", kicker, yy2, "limit", by + 76)

# ---------------- region grid ----------------
REGIONS = [
    ("NORTH AMERICA", NAVY, [
        ("Trump: Iran war ends “whenever I want it”.", "C"),
        ("Trump says he asked Putin to pull back aggression in Europe.", "C"),
        ("US military disables ship breaching Iran blockade in Gulf of Oman.", "C"),
        ("Supreme Court to hear AR-15 ban case.", "C"),
        ("Black Friday: shoppers hunt deals as stocks cap best week in a year.", "C"),
        ("Strobe Talbott, ex-deputy secretary of state, dies at 80.", "C"),
    ]),
    ("LATIN AMERICA", (120, 60, 20), [
        ("Mexico files formal complaint over US DEA tip line.", "C"),
        ("Lula to tap VP Alckmin as public security minister.", "R"),
        ("Venezuela weighs lifting curbs on opposition politicians.", "R"),
        ("Hostages held in Cartagena supermarket after armoured-car heist fails.", "C"),
        ("Costa Rica bars UN rapporteur on Palestinian territory.", "C"),
    ]),
    ("EUROPE", (90, 30, 90), [
        ("EU picks Pablo Hernández de Cos as next ECB president.", "C"),
        ("Zelenskyy: Trump’s “my friend” for Putin is strange; urges US pressure.", "C"),
        ("Thinktank: Russian sabotage raises risk of a mass-casualty event in Europe.", "R"),
        ("Spain votes Sunday as conservatives lead; campaign ends.", "C"),
        ("Norse Atlantic files for bankruptcy as fuel costs soar.", "C"),
        ("SAP weighs major job cuts as AI reshapes the sector.", "R"),
    ]),
    ("MIDDLE EAST", (140, 60, 20), [
        ("Israeli strikes kill 10 in Gaza, incl. a senior Hamas official.", "C"),
        ("Hamas weighs its response to the Gaza strikes.", "C"),
        ("Erdogan completes Turkey’s ratification of the Mecca defence pact.", "C"),
        ("Pakistan hosts defence talks with Saudi Arabia and Turkey.", "C"),
        ("Lebanon PM: proposal to keep UN peacekeepers on.", "C"),
        ("Brent crude nears $98 on Hormuz supply fears.", "C"),
    ]),
    ("AFRICA", (20, 100, 60), [
        ("Congo Ebola passes 12,000 cases; 5,904 dead.", "C"),
        ("Kenyan cult leader guilty of manslaughter over 123 deaths.", "C"),
        ("UN names 16 hunger hotspots as famine risk rises.", "C"),
        ("Kenya faces Sh8.38bn gap for AFCON 2027 and World Athletics 2029.", "C"),
        ("CAF brings VAR to all group-stage matches from today.", "C"),
        ("Kenya records 300 new refugees a day.", "C"),
    ]),
    ("ASIA & PACIFIC", (150, 40, 40), [
        ("Chinese stocks surge as cabinet pledges market support.", "C"),
        ("US proposes tariffs up to 35% on 14 economies; partners reject the case.", "C"),
        ("China investigates Politburo member Chen Jining.", "R"),
        ("North Korea suspends some military aid to Russia.", "R"),
        ("Hong Kong marks a year since the deadly tower fire.", "C"),
        ("India top court sets deadline for food nutrition labels.", "C"),
    ]),
    ("OCEANIA", TEAL, [
        ("NZ final count: coalition 65 of 130 — one short; centrist kingmaker.", "C"),
        ("Solomon Islands signs Australia treaty checking China.", "C"),
    ]),
    ("SPORT & CULTURE", (100, 60, 120), [
        ("NFL Thanksgiving tripleheader ends in comebacks.", "C"),
        ("Britain knock Germany out of Davis Cup despite Zverev win.", "C"),
        ("India fight back vs NZ as Akash Deep takes two on day one.", "C"),
        ("UEFA probes Marseille and Beşiktaş fan clashes.", "C"),
        ("Brahim Díaz signs Real Madrid deal to 2031.", "C"),
        ("Veruschka, one of the first supermodels, dies at 87.", "C"),
    ]),
]
gy0 = 350
COLW = 246
ROWH = 292
max_y_used = 0
for idx, (name, col, stories) in enumerate(REGIONS):
    r, c = divmod(idx, 4)
    x = 8 + c * (COLW + 8)
    y = gy0 + r * (ROWH + 8)
    d.rectangle([x, y, x + COLW, y + ROWH], outline=LINE, width=1, fill=(255, 255, 255))
    d.rectangle([x, y, x + COLW, y + 22], fill=col)
    d.text((x + 8, y + 4), name, font=f_region, fill=(255, 255, 255))
    yy = y + 28
    for text, tg in stories:
        yy = story(x + 8, yy, COLW - 16, text, tg)
        yy += 5
    max_y_used = max(max_y_used, yy)
    if yy > y + ROWH - 4:
        print("OVERFLOW in", name, "yy=", yy, "limit=", y + ROWH)

# ---------------- DATE CHECK + footer ----------------
dy = gy0 + 2 * ROWH + 16
d.rectangle([8, dy, W - 8, dy + 40], outline=RED, width=1, fill=(253, 238, 238))
d.text((16, dy + 4), "DATE CHECK — deliberately left out (not 27 November):",
       font=f_small_b, fill=RED)
para("Houthi strike on Aramco’s Jazan refinery (Thu 26 Nov) · Cairo tanker fire, 31 killed (Wed 25 Nov) · "
     "Iowa Army plant blast (Wed 25 Nov) · Karachi building collapse (earlier in the week) · "
     "Trump–Putin meeting in China (last week; only Trump’s account of it is 27 Nov).",
     f_small, 16, dy + 19, W - 32, 12)
fy = dy + 46
d.text((16, fy), "Every story above happened, or was first reported, on Friday 27 November 2026.",
       font=f_foot, fill=INK)
d.text((16, fy + 13), "Sources: AP · Reuters · BBC · The Guardian · CNBC  —  C = confirmed  ·  R = reported  ·  CL = claimed",
       font=f_foot, fill=GREY)
print("max region y:", max_y_used, "footer ends:", fy + 26, "of", H)

img.save(OUT, format="PNG")
print("saved", OUT, os.path.getsize(OUT), "bytes")
