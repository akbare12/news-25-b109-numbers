#!/usr/bin/env python3
"""Render the 25 Nov 2026 one-page newspaper (1024x1024, <1 MiB).

Angle: NUMBERS. A strip of the 6 biggest numbers of the day on top,
a big-number badge on every hero and card scene, 50 stories / 10 regions.
All facts verified for Wednesday 25 November 2026 (KANON-20261125.md
+ KANON-ADDENDUM-B5.md). No story dated another day is presented as
25 Nov news; left-outs are named in the DATE CHECK bar.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(sz, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, sz)


PAPER = (247, 242, 231)
INK = (20, 20, 20)
NAVY = (14, 42, 71)
NAVY2 = (24, 62, 102)
RED = (185, 28, 28)
GOLD = (201, 162, 39)
GOLD_BG = (243, 217, 139)
GREEN = (22, 120, 60)
AMBER = (176, 118, 0)
WHITE = (255, 255, 255)
GREY = (90, 90, 90)
PANEL = (255, 255, 255)
BORDER = (190, 180, 160)

CERT_COLOR = {"C": GREEN, "R": AMBER, "CL": RED}
CERT_WORD = {"C": "CONFIRMED", "R": "REPORTED", "CL": "CLAIMED"}

# --- the 6 biggest numbers of the day (top strip) ---
NUMBERS = [
    ("-6.16%", "KOSPI, SEOUL"),
    ("20%", "CHINA TARIFF"),
    ("76", "HOSTAGES FREED"),
    ("31", "DEAD IN CAIRO"),
    ("9,500 LBS", "EXPLOSIVE, IOWA"),
    ("$740M", "SOLOMONS PACT"),
]

HEROES = [
    dict(region="TRADE WAR", kicker="WASHINGTON - TRADE", cert="C",
         headline="TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
         deck="China faces 20%, the highest rate; EU capped at 15%. "
              "Duties may start in January after a hearing.",
         why="WHY IT MATTERS: The global trade fight just widened.",
         badge="20%", scene="tariff"),
    dict(region="MARKETS", kicker="SEOUL - MARKETS", cert="C",
         headline="KOSPI CRASHES 6.16% AS AI RALLY UNWINDS",
         deck="Samsung -9.87% and SK Hynix -11.05% lead the rout as AI "
              "spending doubts spread from Wall Street.",
         why="WHY IT MATTERS: Asia's AI boom reprices in one day.",
         badge="-6.16%", scene="kospi"),
    dict(region="SPACE", kicker="JIUQUAN - SPACE", cert="C",
         headline="FIRST FOREIGN ASTRONAUT BOARDS TIANGONG",
         deck="Shenzhou-24 docks in 3.5 hours. Pakistan's Zeeshan Ali, 40, "
              "is the first foreigner aboard Tiangong.",
         why="WHY IT MATTERS: China's station opens to the world.",
         badge="1ST", scene="shenzhou"),
]

CARDS = [
    dict(region="MIDDLE EAST", cert="C", badge="4 DEAD", scene="gaza",
         headline="ISRAEL KILLS SENIOR HAMAS SECURITY CHIEF",
         deck="Abuelouf, his wife and two daughters die in Shati camp strike."),
    dict(region="AFRICA", cert="C", badge="31 DEAD", scene="cairo",
         headline="FUEL TANKER FIRE KILLS 31 IN CAIRO",
         deck="Tanker overturns on Cairo's Ring Road; fire spreads to 27 cars."),
    dict(region="LATIN AMERICA", cert="C", badge="76 FREED", scene="cartagena",
         headline="76 HOSTAGES FREED IN CARTAGENA SIEGE",
         deck="Troops storm an Exito store after an 18-hour siege; 4 arrested."),
    dict(region="SE ASIA", cert="C", badge="9 DEAD", scene="bogor",
         headline="9 DEAD, 17 TRAPPED IN FLOODED GOLD MINE",
         deck="Flooded 100-m shaft near Bogor; illegal mine, 11 miners escape."),
    dict(region="PACIFIC", cert="C", badge="$740M", scene="solomons",
         headline="AUSTRALIA SIGNS $740M SOLOMONS PACT",
         deck="Canberra becomes the Solomons' primary security partner."),
    dict(region="USA", cert="C", badge="9,500 LBS", scene="iowa",
         headline="ARMY BLOWS UP 9,500 LBS OF EXPLOSIVE",
         deck="Entire US stockpile of lead azide destroyed in Iowa; no lead found."),
    dict(region="USA", cert="C", badge="90 DAYS", scene="abrego",
         headline="ABREGO GARCIA LANDS IN SPAIN",
         deck="\"This time I am leaving with my freedom,\" he tells reporters."),
    dict(region="USA", cert="C", badge="100TH", scene="macys",
         headline="MACY'S PARADE POSTPONED AFTER 100 YEARS",
         deck="Nor'easter grounds the balloons; parade moves to Saturday 28 Nov."),
    dict(region="USA", cert="C", badge="4.3%", scene="gdp",
         headline="US GDP REVISED UP TO 4.3% IN Q3",
         deck="Core inflation 3.3%; consumer confidence at a near two-year high."),
    dict(region="MARKETS", cert="C", badge="-4.8%", scene="asia",
         headline="SELL-OFF SPREADS: TAIEX -4.8%, NIKKEI -2.8%",
         deck="Taiwan and Japan follow Seoul lower as chip shares slide."),
]

# (region, one-line fact, certainty) -- 37 items
ALSO = [
    ("TRADE WAR", "CHINA 20% - top rate; 40% if the Jan 10 truce ends", "C"),
    ("TRADE WAR", "VIETNAM 20% - rises to 35% if talks fail", "C"),
    ("TRADE WAR", "INDIA 17% - rises to 25% if talks fail", "C"),
    ("TRADE WAR", "INDONESIA 18% - one of five Asian states at 18%", "C"),
    ("TRADE WAR", "MALAYSIA 18% - same rate as Indonesia, Thailand", "C"),
    ("TRADE WAR", "THAILAND 18% - same band as its neighbours", "C"),
    ("TRADE WAR", "CAMBODIA 18% - textiles face the new duty", "C"),
    ("TRADE WAR", "BANGLADESH 18% - garments hit by the new duty", "C"),
    ("TRADE WAR", "SINGAPORE 10% - the lowest rate of the 14", "C"),
    ("TRADE WAR", "BRAZIL: 10% ON EMBRAER JETS - plus sugar duties", "C"),
    ("EUROPE", "EU CAPPED AT 15% - Brussels rate below China's", "C"),
    ("EUROPE", "MEXICO AND NORWAY EXCLUDED - for now, says USTR", "C"),
    ("MARKETS", "SAMSUNG -9.87% - closes at 170,700 won", "C"),
    ("MARKETS", "SK HYNIX -11.05% - closes at 1,030,000 won", "C"),
    ("MARKETS", "FOREIGNERS SELL KRW 1.95TN - net outflow in Seoul", "R"),
    ("MARKETS", "SIDECAR TRIPS 09:08 - Seoul breaker halts the slide", "C"),
    ("MARKETS", "KOSPI LOWEST SINCE 13 JAN - 24 Nov rally wiped out", "C"),
    ("MARKETS", "S&P 500 -0.25% - Wall Street ends lower Wednesday", "C"),
    ("SPACE", "ALI, 40 - first Pakistani in orbit", "C"),
    ("SPACE", "TANG HONGBO - third visit to Tiangong", "C"),
    ("SPACE", "WU YI - first spaceflight for the engineer", "C"),
    ("SPACE", "ALI STAYS 5-10 DAYS - returns aboard Shenzhou-23", "C"),
    ("MIDDLE EAST", "KARAMA STRIKE KILLS 1 - second Gaza strike of day", "R"),
    ("MIDDLE EAST", "IDF: ABUELOUF PLANNED ATTACKS - breaching truce", "CL"),
    ("AFRICA", "27 VEHICLES BURN - 39 ambulances sent to the scene", "C"),
    ("AFRICA", "21 INJURED - Cairo toll may still rise, ministry says", "C"),
    ("AFRICA", "SUDAN: 19 CIVILIANS KILLED - reported 25 Nov", "R"),
    ("AFRICA", "LIBYA: LNA VOWS RETALIATION - attack was 22 Nov", "R"),
    ("AFRICA", "DRIVER LOST CONTROL - prosecution's first account", "R"),
    ("LATIN AMERICA", "1 CAPTOR KILLED, 4 ARRESTED - siege ends at dawn", "C"),
    ("SE ASIA", "100-M SHAFT - 26 trapped since Monday night", "C"),
    ("SE ASIA", "11 MINERS ESCAPED - mine illegal, not Antam's", "R"),
    ("PACIFIC", "$670M GRANTS + $70M LOANS - the 10-year package", "C"),
    ("PACIFIC", "NO FOREIGN BASE - treaty bars military bases", "C"),
    ("USA", "EPA: 0.0 LEAD - no lead detected after the blast", "C"),
    ("USA", "GUSTS 50-65 MPH - balloons grounded past 34 mph", "C"),
    ("USA", "CONFIDENCE HIGHEST IN ~2 YEARS - US consumers upbeat", "R"),
]

REGIONS = [("TRADE WAR", 11), ("EUROPE", 2), ("MARKETS", 8), ("SPACE", 5),
           ("MIDDLE EAST", 3), ("AFRICA", 6), ("LATIN AMERICA", 2),
           ("SE ASIA", 3), ("PACIFIC", 3), ("USA", 7)]

UTC = [
    ("00:08", "Kospi sidecar trips as Seoul opens"),
    ("00:18", "Shenzhou-24 lifts off from Jiuquan"),
    ("06:30", "Cartagena siege stormed; 76 freed"),
    ("06:35", "Shenzhou crew enters Tiangong"),
    ("15:00", "Iowa Army detonates 9,500 lbs of lead azide"),
    ("21:00", "Wall Street closes; S&P 500 down 0.25%"),
]

# map pins: (x, y, label, label dx, label dy) inside the 560x164 map panel
PINS = [
    (158, 56, "WASHINGTON", -52, 10),
    (170, 36, "NEW YORK", 11, -4),
    (142, 43, "IOWA", -36, -4),
    (274, 43, "MADRID", 11, -4),
    (336, 44, "GAZA", 11, -11),
    (322, 62, "CAIRO", -40, 5),
    (332, 80, "DAMAZIN", 11, -4),
    (166, 76, "CARTAGENA", 11, -4),
    (429, 44, "JIUQUAN", -44, -13),
    (472, 46, "SEOUL", 11, -4),
    (441, 95, "BOGOR", 11, -4),
    (522, 98, "HONIARA", -48, 9),
    (506, 125, "CANBERRA", -60, -4),
]

DATE_CHECK_1 = "DATE CHECK - WEDNESDAY, NOVEMBER 25, 2026"
DATE_CHECK_2 = ("LEFT OUT - DATED OTHER DAYS: HUAWEI VERDICT 24 NOV - "
                "PIF TOWER STRIKE 24 NOV - SUDAN STRIKES 24 NOV NIGHT")


# ---------------------------------------------------------------- helpers
def wrap(d, s, f, maxw):
    """Greedy word wrap; returns list of lines that all fit maxw."""
    lines, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, s, f, maxw, maxlines, tag):
    lines = wrap(d, s, f, maxw)
    assert len(lines) <= maxlines, "OVERFLOW %s: %r -> %d lines %r" % (
        tag, s, len(lines), lines)
    for ln in lines:
        assert d.textlength(ln, font=f) <= maxw, "LINE TOO WIDE %s: %r" % (tag, ln)
    return lines


def fit_one(d, s, f, maxw, tag):
    assert d.textlength(s, font=f) <= maxw, "TOO WIDE %s: %r (%d > %d)" % (
        tag, s, d.textlength(s, font=f), maxw)
    return s


def cert_chip(d, x, y, cert):
    """Small certainty chip; returns its width. Top-left anchored."""
    f = font(9, bold=True)
    tw = d.textlength(cert, font=f)
    w, h = int(tw) + 8, 14
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=CERT_COLOR[cert])
    d.text((x + 4, y + 2), cert, font=f, fill=WHITE)
    return w


def num_badge(d, tile_w, tile_h, text, size, bg, fg):
    """Big-number badge, bottom-right INSIDE the tile with a 5px inset."""
    f = font(size, bold=True)
    tw = d.textlength(text, font=f)
    pad = 7 if size > 14 else 4
    bw, bh = int(tw) + 2 * pad, size + 2 * pad - 2
    x0, y0 = tile_w - 5 - bw, tile_h - 5 - bh
    assert x0 >= 0 and y0 >= 0, "BADGE DOES NOT FIT: %r" % text
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=5, fill=bg)
    d.text((x0 + pad, y0 + pad - 1), text, font=f, fill=fg)
    return (x0, y0, x0 + bw, y0 + bh)


# ---------------------------------------------------------------- scenes
# Every scene is painted on its own tile image and pasted whole, so no
# element can ever bleed into a neighbouring panel.
def tile(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def paint_tariff(w, h):
    img, d = tile(w, h, (168, 205, 232))
    d.rectangle([0, 0, w, 52], fill=(214, 232, 244))
    d.ellipse([w - 62, 8, w - 30, 40], fill=(245, 214, 120))  # sun
    d.rectangle([0, 52, w, h], fill=(46, 98, 140))  # sea
    d.rectangle([0, 60, w, 66], fill=(120, 170, 205))
    # container ship: hull + stacked containers
    d.polygon([(18, 66), (w - 18, 66), (w - 34, 88), (34, 88)], fill=(30, 30, 34))
    cols = [(185, 28, 28), (201, 162, 39), (24, 90, 140), (22, 120, 60)]
    for r in range(2):
        for c in range(7):
            x0 = 30 + c * 38
            y0 = 34 + r * 16
            d.rectangle([x0, y0, x0 + 34, y0 + 13], fill=cols[(r + c) % 4])
    d.rectangle([w - 96, 20, w - 88, 34], fill=(60, 60, 66))  # funnel
    return img


def paint_kospi(w, h):
    img, d = tile(w, h, (14, 42, 71))
    for gx in range(0, w, 33):
        d.line([(gx, 0), (gx, h)], fill=(36, 68, 100), width=1)
    for gy in range(0, h, 24):
        d.line([(0, gy), (w, gy)], fill=(36, 68, 100), width=1)
    pts = [(8, 14), (60, 22), (110, 18), (160, 38), (210, 52), (260, 62), (312, 86)]
    d.line(pts, fill=(235, 60, 60), width=4, joint="curve")
    d.polygon([(312, 86), (296, 78), (300, 90)], fill=(235, 60, 60))
    d.ellipse([4, 10, 12, 18], fill=(255, 255, 255))
    return img


def paint_shenzhou(w, h):
    img, d = tile(w, h, (10, 16, 40))
    import random
    rnd = random.Random(25)
    for _ in range(46):
        x, y = rnd.randint(2, w - 2), rnd.randint(2, h - 30)
        d.ellipse([x, y, x + 2, y + 2], fill=(220, 225, 240))
    d.ellipse([w - 78, 6, w - 58, 26], fill=(214, 228, 240))  # moon
    # rocket: body, tip, fins, flame
    d.polygon([(150, 8), (158, 8), (166, 22), (150, 22)], fill=(185, 28, 28))
    d.rectangle([150, 22, 166, 62], fill=(240, 240, 240))
    d.polygon([(150, 62), (142, 74), (150, 70)], fill=(185, 28, 28))
    d.polygon([(166, 62), (174, 74), (166, 70)], fill=(185, 28, 28))
    d.polygon([(152, 74), (164, 74), (158, 92)], fill=(245, 160, 40))
    # station arc
    d.rectangle([w - 120, 58, w - 30, 66], fill=(200, 205, 215))
    d.rectangle([w - 96, 50, w - 54, 58], fill=(160, 166, 178))
    d.rectangle([w - 70, 66, w - 58, 78], fill=(160, 166, 178))
    return img


def paint_card(kind, w, h):
    """Small 195x52 mini-scenes, all shapes kept inside the tile."""
    if kind == "gaza":
        img, d = tile(w, h, (232, 196, 150))
        for i, bh in enumerate([30, 44, 26, 38, 22]):
            x0 = 8 + i * 36
            d.rectangle([x0, h - bh, x0 + 28, h], fill=(70, 62, 58))
        d.polygon([(150, 6), (156, 16), (166, 16), (158, 22), (162, 32),
                   (150, 26), (138, 32), (142, 22), (134, 16), (144, 16)],
                  fill=(185, 28, 28))
    elif kind == "cairo":
        img, d = tile(w, h, (40, 36, 34))
        d.polygon([(150, 8), (168, 30), (176, 46), (132, 46), (142, 30)],
                  fill=(245, 140, 30))
        d.polygon([(152, 24), (164, 36), (170, 46), (140, 46), (146, 36)],
                  fill=(250, 210, 60))
        d.rectangle([14, 30, 78, 44], fill=(120, 120, 124))
        d.ellipse([22, 42, 32, 50], fill=(20, 20, 20))
        d.ellipse([62, 42, 72, 50], fill=(20, 20, 20))
    elif kind == "cartagena":
        img, d = tile(w, h, (28, 120, 130))
        d.rectangle([10, 18, 120, h], fill=(240, 235, 220))
        for i in range(5):
            d.rectangle([14 + i * 22, 18, 32 + i * 22, 28],
                        fill=(185, 28, 28) if i % 2 == 0 else (255, 255, 255))
        d.rectangle([52, 34, 78, h], fill=(60, 90, 120))
        d.polygon([(150, 8), (176, 8), (176, 30), (163, 44), (150, 30)],
                  fill=(201, 162, 39))
        d.text((159, 16), "S", font=font(14, bold=True), fill=NAVY)
    elif kind == "bogor":
        img, d = tile(w, h, (120, 84, 52))
        d.rectangle([86, 0, 112, h], fill=(30, 22, 16))  # shaft
        d.rectangle([86, 0, 112, 10], fill=(0, 0, 0))
        for yy in (34, 42, 50):
            d.arc([8, yy - 8, 60, yy + 8], 0, 180, fill=(120, 190, 230), width=3)
            d.arc([130, yy - 8, 182, yy + 8], 0, 180, fill=(120, 190, 230), width=3)
        d.polygon([(20, 34), (34, 18), (48, 34)], fill=(22, 120, 60))
    elif kind == "solomons":
        img, d = tile(w, h, (150, 200, 230))
        d.rectangle([0, 36, w, h], fill=(40, 110, 160))
        d.pieslice([30, 22, 150, 62], 180, 360, fill=(34, 139, 80))
        d.line([(96, 24), (96, 6)], fill=(90, 60, 30), width=3)
        d.line([(96, 6), (116, 12)], fill=(22, 120, 60), width=3)
        d.line([(96, 6), (76, 12)], fill=(22, 120, 60), width=3)
        d.ellipse([160, 8, 184, 32], fill=(245, 214, 120))
    elif kind == "iowa":
        img, d = tile(w, h, (90, 90, 92))
        d.polygon([(150, 4), (158, 18), (172, 18), (162, 28), (168, 42),
                   (152, 34), (138, 42), (144, 28), (134, 18), (148, 18)],
                  fill=(250, 200, 40))
        for i in range(4):
            d.rectangle([16 + i * 22, 30, 34 + i * 22, 48], fill=(150, 40, 30))
        d.rectangle([16, 26, 104, 30], fill=(110, 30, 22))
    elif kind == "abrego":
        img, d = tile(w, h, (170, 205, 235))
        d.ellipse([160, 6, 186, 32], fill=(245, 214, 120))
        d.polygon([(20, 26), (120, 26), (150, 32), (120, 38), (30, 38)],
                  fill=(255, 255, 255))
        d.polygon([(60, 26), (78, 12), (88, 26)], fill=(255, 255, 255))
        d.polygon([(60, 38), (78, 48), (88, 38)], fill=(235, 235, 235))
        d.rectangle([0, 46, w, h], fill=(120, 170, 205))
    elif kind == "macys":
        img, d = tile(w, h, (185, 215, 240))
        d.ellipse([70, 2, 130, 40], fill=(185, 28, 28))  # balloon
        d.line([(100, 40), (96, 48)], fill=(90, 60, 30), width=2)
        for i, bh in enumerate([18, 26, 14]):
            x0 = 12 + i * 30
            d.rectangle([x0, h - bh, x0 + 22, h], fill=(70, 80, 100))
        for i, bh in enumerate([22, 16, 28]):
            x0 = 108 + i * 30
            d.rectangle([x0, h - bh, x0 + 22, h], fill=(70, 80, 100))
    elif kind == "gdp":
        img, d = tile(w, h, (235, 240, 225))
        bars = [14, 20, 18, 28, 36]
        for i, bh in enumerate(bars):
            x0 = 14 + i * 34
            d.rectangle([x0, h - 6 - bh, x0 + 24, h - 6], fill=(22, 120, 60))
        d.line([(10, h - 12), (44, h - 26), (78, h - 24), (112, h - 34),
                (146, h - 42)], fill=(185, 28, 28), width=3)
        d.polygon([(146, h - 42), (136, h - 40), (144, h - 32)], fill=(185, 28, 28))
    elif kind == "asia":
        img, d = tile(w, h, (30, 34, 48))
        d.line([(10, 10), (60, 18), (110, 16), (160, 36)], fill=(235, 60, 60),
               width=4, joint="curve")
        d.polygon([(160, 36), (146, 32), (156, 46)], fill=(235, 60, 60))
        d.text((18, 26), "TAIPEI - TOKYO", font=font(9, bold=True), fill=(200, 205, 215))
    else:
        raise ValueError("unknown scene %r" % kind)
    return img


PAINT_HERO = {"tariff": paint_tariff, "kospi": paint_kospi, "shenzhou": paint_shenzhou}


# ---------------------------------------------------------------- layout
def draw_masthead(d):
    d.rectangle([0, 0, W, 58], fill=NAVY)
    d.text((12, 7), "THE WORLD TODAY", font=font(30, bold=True), fill=(247, 242, 231))
    date = "Wednesday 25 November 2026"
    df = font(15, bold=True)
    d.text((W - 12 - d.textlength(date, font=df), 12), date, font=df,
           fill=(243, 217, 139))
    sub = "50 STORIES  -  10 REGIONS  -  ALL FIGURES VERIFIED FOR 25 NOV 2026"
    d.text((W - 12 - d.textlength(sub, font=font(9, bold=True)), 36), sub,
           font=font(9, bold=True), fill=(200, 210, 225))


def draw_numbers(d):
    y0, y1 = 58, 104
    d.rectangle([0, y0, W, y1], fill=GOLD_BG)
    cw = W // 6
    for i, (num, label) in enumerate(NUMBERS):
        x0 = i * cw
        if i:
            d.line([(x0, y0 + 6), (x0, y1 - 6)], fill=(160, 130, 60), width=1)
        nf = font(20, bold=True)
        lf = font(8, bold=True)
        # number centred in its cell, label centred below it -- never overlapping
        nw = d.textlength(num, font=nf)
        d.text((x0 + (cw - nw) / 2, y0 + 5), num, font=nf, fill=NAVY)
        lw = d.textlength(label, font=lf)
        d.text((x0 + (cw - lw) / 2, y0 + 30), label, font=lf, fill=(90, 60, 10))


def draw_hero(d, img, hero, x, y, pw, ph):
    d.rectangle([x, y, x + pw, y + ph], fill=PANEL, outline=BORDER, width=1)
    scene = PAINT_HERO[hero["scene"]](pw, 96)
    sd = ImageDraw.Draw(scene)
    num_badge(sd, pw, 96, hero["badge"], 26, RED, WHITE)
    cert_chip(sd, 6, 6, hero["cert"])
    img.paste(scene, (x + 1, y + 1))
    ty = y + 102
    d.text((x + 8, ty), hero["kicker"], font=font(9, bold=True), fill=RED)
    d.text((x + pw - 8 - d.textlength(hero["region"], font=font(9, bold=True)), ty),
           hero["region"], font=font(9, bold=True), fill=GREY)
    lines = fit_lines(d, hero["headline"], font(15, bold=True), pw - 16, 2, "hero-hl")
    ly = ty + 15
    for ln in lines:
        d.text((x + 8, ly), ln, font=font(15, bold=True), fill=INK)
        ly += 18
    dlines = fit_lines(d, hero["deck"], font(10), pw - 16, 2, "hero-deck")
    dy = ty + 15 + 2 * 18 + 3
    for ln in dlines:
        d.text((x + 8, dy), ln, font=font(10), fill=(40, 40, 40))
        dy += 13
    # WHY IT MATTERS sits a full gap below the deck, never touching it
    wy = dy + 9
    assert wy + 13 <= y + ph - 6, "WHY overflows hero panel"
    fit_one(d, hero["why"], font(10, bold=True), pw - 16, "hero-why")
    d.text((x + 8, wy), hero["why"], font=font(10, bold=True), fill=NAVY2)


def draw_date_check(d):
    y0 = 340
    d.rectangle([8, y0, W - 8, y0 + 32], fill=(255, 250, 235), outline=RED, width=1)
    d.rectangle([8, y0, 14, y0 + 32], fill=RED)
    f1 = font(12, bold=True)
    fit_one(d, DATE_CHECK_1, f1, W - 40, "datecheck-1")
    d.text((22, y0 + 3), DATE_CHECK_1, font=f1, fill=RED)
    f2 = font(10)
    fit_one(d, DATE_CHECK_2, f2, W - 40, "datecheck-2")
    d.text((22, y0 + 18), DATE_CHECK_2, font=f2, fill=INK)


def draw_card(d, img, card, x, y, pw, ph):
    d.rectangle([x, y, x + pw, y + ph], fill=PANEL, outline=BORDER, width=1)
    scene = paint_card(card["scene"], pw, 52)
    sd = ImageDraw.Draw(scene)
    num_badge(sd, pw, 52, card["badge"], 11, NAVY, WHITE)
    cert_chip(sd, 5, 5, card["cert"])
    img.paste(scene, (x + 1, y + 1))
    ty = y + 57
    lines = fit_lines(d, card["headline"], font(11, bold=True), pw - 12, 2, "card-hl")
    ly = ty
    for ln in lines:
        d.text((x + 6, ly), ln, font=font(11, bold=True), fill=INK)
        ly += 13
    dlines = fit_lines(d, card["deck"], font(9), pw - 12, 2, "card-deck")
    dy = ty + 2 * 13 + 2
    for ln in dlines:
        d.text((x + 6, dy), ln, font=font(9), fill=(60, 60, 60))
        dy += 11
    assert dy <= y + ph - 4, "card deck overflows: %r" % card["headline"]


# ---------------------------------------------------------------- map
def mx(lon):
    return 8 + (lon + 180) / 360.0 * 544


def my(lat):
    return 6 + (75 - lat) / 130.0 * 152


CONTINENTS = {
    "N AMERICA": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
                  (-85, 70), (-75, 72), (-60, 60), (-55, 47), (-65, 45),
                  (-75, 35), (-80, 25), (-85, 20), (-90, 15), (-95, 16),
                  (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60),
                  (-155, 58), (-165, 60)],
    "S AMERICA": [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, 0),
                  (-40, -5), (-35, -10), (-40, -20), (-48, -28), (-55, -35),
                  (-65, -45), (-70, -52), (-73, -40), (-72, -25), (-78, -15),
                  (-80, -5)],
    "EUROPE": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57),
               (10, 59), (18, 56), (21, 55), (28, 58), (30, 60), (25, 65),
               (20, 70), (15, 70), (10, 65), (5, 60), (-5, 58), (-10, 52),
               (-10, 43)],
    "AFRICA": [(-17, 15), (-15, 25), (-10, 30), (0, 36), (10, 37), (20, 32),
               (30, 31), (35, 28), (40, 20), (43, 12), (48, 10), (51, 12),
               (45, 0), (40, -10), (35, -20), (32, -28), (25, -34),
               (18, -35), (15, -27), (12, -18), (9, -5), (9, 0), (0, 5),
               (-8, 5), (-13, 8), (-17, 12)],
    "ASIA": [(40, 70), (50, 72), (60, 72), (70, 73), (80, 73), (100, 75),
             (120, 75), (140, 72), (160, 70), (178, 66), (170, 60),
             (160, 55), (155, 50), (150, 45), (140, 40), (135, 35),
             (130, 33), (127, 35), (122, 30), (120, 25), (110, 20),
             (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15),
             (75, 10), (72, 20), (65, 25), (60, 25), (55, 26), (50, 28),
             (48, 30), (43, 35), (40, 40), (38, 45), (40, 55), (40, 65)],
    "AUSTRALIA": [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
                  (130, -32), (135, -35), (140, -38), (145, -38), (150, -37),
                  (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
                  (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
                  (126, -14), (122, -17), (118, -20)],
}


def draw_map(d):
    x0, y0, mw, mh = 8, 648, 560, 164
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(207, 227, 242),
                outline=BORDER, width=1)
    d.text((x0 + 8, y0 + 4), "THE WORLD - 13 PLACES THAT MADE THE NEWS",
           font=font(10, bold=True), fill=NAVY)
    for lon in range(-180, 181, 60):
        d.line([(mx(lon), y0 + 20), (mx(lon), y0 + mh - 4)],
               fill=(230, 238, 245), width=1)
    for lat in range(-60, 76, 30):
        d.line([(x0 + 4, my(lat)), (x0 + mw - 4, my(lat))],
               fill=(230, 238, 245), width=1)
    for pts in CONTINENTS.values():
        xy = [(mx(lo) + x0 - 8, my(la) + y0 - 6) for lo, la in pts]
        d.polygon(xy, fill=(232, 220, 195), outline=(170, 155, 120))
    lf = font(8, bold=True)
    for i, (px, py, label, ldx, ldy) in enumerate(PINS, start=1):
        cx, cy = x0 + px, y0 + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE, width=1)
        n = str(i)
        d.text((cx - d.textlength(n, font=font(8, bold=True)) / 2, cy - 6), n,
               font=font(8, bold=True), fill=WHITE)
        lx, ly = cx + ldx, cy + ldy
        assert 0 <= lx - x0 and lx + d.textlength(label, font=lf) <= x0 + mw, \
            "pin label out of map: %s" % label
        d.text((lx, ly), label, font=lf, fill=INK)


def draw_utc(d):
    x0, y0, pw, ph = 576, 648, 440, 164
    d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=PANEL, outline=BORDER, width=1)
    d.text((x0 + 10, y0 + 6), "THE DAY IN UTC - SIX MOMENTS",
           font=font(11, bold=True), fill=NAVY)
    d.line([(x0 + 10, y0 + 24), (x0 + pw - 10, y0 + 24)], fill=BORDER, width=1)
    y = y0 + 30
    for t, ev in UTC:
        line = "%s UTC  -  %s" % (t, ev)
        fit_one(d, line, font(10), pw - 20, "utc")
        d.text((x0 + 10, y), t + " UTC", font=font(10, bold=True), fill=RED)
        d.text((x0 + 74, y), "-  " + ev, font=font(10), fill=INK)
        y += 14
    y += 6
    d.line([(x0 + 10, y), (x0 + pw - 10, y)], fill=BORDER, width=1)
    y += 6
    d.text((x0 + 10, y), "HOW SURE:  C = CONFIRMED   R = REPORTED   CL = CLAIMED",
           font=font(10, bold=True), fill=NAVY)
    y += 15
    d.text((x0 + 10, y), "Claims are labelled, never stated as fact.",
           font=font(9), fill=GREY)
    assert y + 12 <= y0 + ph - 4, "utc panel overflows"


def draw_also(d):
    y0 = 814
    d.text((8, y0), "ALSO TODAY - 37 MORE STORIES",
           font=font(12, bold=True), fill=NAVY)
    d.text((W - 8 - d.textlength("EVERY ITEM CARRIES ITS CERTAINTY LETTER",
                                 font=font(9, bold=True)), y0 + 2),
           "EVERY ITEM CARRIES ITS CERTAINTY LETTER", font=font(9, bold=True),
           fill=GREY)
    d.line([(8, y0 + 17), (W - 8, y0 + 17)], fill=BORDER, width=1)
    cols = [ALSO[i::3] for i in range(3)]
    xs = [8, 347, 686]
    cw = 330
    f = font(9)
    for ci, col in enumerate(cols):
        y = y0 + 21
        for region, text, cert in col:
            line = "- %s [%s]" % (text, cert)
            fit_one(d, line, f, cw, "also")
            d.text((xs[ci], y), "- ", font=f, fill=RED)
            tw = d.textlength(text, font=f)
            d.text((xs[ci] + 10, y), text, font=f, fill=INK)
            d.text((xs[ci] + 10 + tw + 3, y), "[%s]" % cert,
                   font=font(9, bold=True), fill=CERT_COLOR[cert])
            y += 10
        assert y <= 968, "also column overflows"


def draw_footer(d):
    y0 = 972
    parts = ["%s %d" % (name, n) for name, n in REGIONS]
    bar = "  -  ".join(parts) + "   =   TOTAL 50"
    bf = font(11, bold=True)
    fit_one(d, bar, bf, W - 16, "region-bar")
    d.text(((W - d.textlength(bar, font=bf)) / 2, y0), bar, font=bf, fill=NAVY)
    src = ("Sources: Reuters - AP - BBC - CNN - Xinhua - Korea Exchange - "
           "pm.gov.au - All figures verified for Wednesday 25 November 2026.")
    sf = font(9)
    fit_one(d, src, sf, W - 16, "sources")
    d.text(((W - d.textlength(src, font=sf)) / 2, y0 + 16), src, font=sf, fill=GREY)
    d.text(((W - d.textlength("THE WORLD TODAY - 25 NOV 2026", font=font(8))) / 2,
            y0 + 29), "THE WORLD TODAY - 25 NOV 2026", font=font(8), fill=GREY)


def main():
    # --- count checks: 50 stories / 10 regions / 3+10+37 ---
    assert len(HEROES) == 3, len(HEROES)
    assert len(CARDS) == 10, len(CARDS)
    assert len(ALSO) == 37, len(ALSO)
    assert len(UTC) == 6, len(UTC)
    assert len(PINS) == 13, len(PINS)
    assert len(NUMBERS) == 6, len(NUMBERS)
    counts = {}
    for h in HEROES:
        counts[h["region"]] = counts.get(h["region"], 0) + 1
    for c in CARDS:
        counts[c["region"]] = counts.get(c["region"], 0) + 1
    for r, _, _ in ALSO:
        counts[r] = counts.get(r, 0) + 1
    assert sorted(counts.items()) == sorted(REGIONS), counts
    assert sum(counts.values()) == 50, counts
    for cert in [h["cert"] for h in HEROES] + [c["cert"] for c in CARDS] + \
            [a[2] for a in ALSO]:
        assert cert in CERT_COLOR, cert

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_numbers(d)
    hx = [8, 347, 686]
    for hero, x in zip(HEROES, hx):
        draw_hero(d, img, hero, x, 108, 330, 228)
    draw_date_check(d)
    cx = [8, 211, 414, 617, 820]
    for row, y in enumerate((376, 512)):
        for card, x in zip(CARDS[row * 5:(row + 1) * 5], cx):
            draw_card(d, img, card, x, y, 195, 128)
    draw_map(d)
    draw_utc(d)
    draw_also(d)
    draw_footer(d)

    img.save(OUT, optimize=True)
    raw = open(OUT, "rb").read()
    size = len(raw)
    assert img.size == (1024, 1024), img.size
    assert size < 1024 * 1024, "entry.png too big: %d bytes" % size
    sha = hashlib.sha256(raw).hexdigest()
    print("entry.png %dx%d %d bytes sha256=%s" % (1024, 1024, size, sha))
    print("stories=50 regions=10 heroes=3 cards=10 also=37 utc=6 pins=13")
    # dead-area check: every hero/card panel must carry real ink, not paper
    px = img.load()
    for name, (x0, y0, x1, y1) in [
            ("hero1", (8, 108, 338, 336)), ("hero2", (347, 108, 677, 336)),
            ("hero3", (686, 108, 1016, 336)),
            ("cards-r1", (8, 376, 1016, 504)), ("cards-r2", (8, 512, 1016, 640)),
            ("map", (8, 648, 568, 812)), ("also", (8, 814, 1016, 968))]:
        ink = 0
        total = 0
        for yy in range(y0, y1, 7):
            for xx in range(x0, x1, 7):
                total += 1
                r, g, b = px[xx, yy]
                if abs(r - 247) + abs(g - 242) + abs(b - 231) > 60:
                    ink += 1
        frac = ink / total
        print("%s ink=%.2f" % (name, frac))
        assert frac > 0.05, "dead area: %s ink=%.2f" % (name, frac)


if __name__ == "__main__":
    main()
