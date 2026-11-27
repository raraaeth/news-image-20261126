#!/usr/bin/env python3
"""news-image-20261126 — one 1024x1024 image summing up Thu 26 Nov 2026 world news.
Fresh renderer written from the build brief only. Python 3 + Pillow, no network,
all data hardcoded. Deterministic: no timestamps, no randomness, fixed fonts.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def trunc(draw, text, fnt, max_w):
    """Truncate with ellipsis to fit max_w."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "...", font=fnt) > max_w:
        text = text[:-1]
    return text + "..."


# ---------------------------------------------------------------- palette
CREAM = (248, 244, 236)
INK = (22, 22, 22)
NAVY = (22, 35, 63)
GOLD = (217, 164, 65)
RED = (179, 32, 44)
SLATE = (52, 68, 92)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
BORDER = (200, 192, 176)
MUTED = (90, 88, 82)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 100], fill=NAVY)
mast = font(FB, 15)
d.text((W // 2, 12), "T H E   W O R L D   I N   O N E   D A Y",
       font=mast, fill=GOLD, anchor="ma")
date_f = font(FB, 34)
d.text((W // 2, 34), "THURSDAY 26 NOVEMBER 2026", font=date_f,
       fill=WHITE, anchor="ma")
d.rectangle([14, 96, W - 14, 98], fill=GOLD)

# ---------------------------------------------------------------- lead panel
d.rectangle([14, 108, W - 14, 216], fill=CARD, outline=BORDER)
d.rectangle([14, 108, 20, 216], fill=RED)
lead_head = "DRONE STRIKE KILLS 2 ITALIANS IN KUWAIT \u2014 IRAN DENIES ROLE"
lead_sub = ("Kuwait blames Tehran for the attack on a military site; Iran denies it "
            "and offers a joint inquiry. Why it matters: a direct Iran\u2013Gulf clash "
            "would threaten oil and regional security. Some reports say the deaths "
            "came from debris of drones shot down. (Reuters / BBC)")
hf = font(FB, 23)
lines = wrap(d, lead_head, hf, 680)
y = 118
for ln in lines:
    d.text((30, y), ln, font=hf, fill=RED)
    y += 27
sf = font(FR, 11)
for ln in wrap(d, lead_sub, sf, 680):
    d.text((30, y), ln, font=sf, fill=INK)
    y += 14

# lead scene: drone over a military site, explosion burst (right side)
sx, sy, sw, sh = 724, 114, 272, 96
d.rectangle([sx, sy, sx + sw, sy + sh], fill=(214, 226, 238))
d.rectangle([sx, sy + 62, sx + sw, sy + sh], fill=(150, 148, 132))  # ground
d.rectangle([sx + 18, sy + 44, sx + 52, sy + 62], fill=(120, 116, 104))  # bunker
d.rectangle([sx + 60, sy + 50, sx + 84, sy + 62], fill=(120, 116, 104))
d.rectangle([sx + 150, sy + 38, sx + 196, sy + 62], fill=(105, 100, 88))  # radar tower
d.line([sx + 173, sy + 38, sx + 173, sy + 22], fill=(60, 58, 50), width=3)
d.ellipse([sx + 166, sy + 14, sx + 180, sy + 28], outline=(60, 58, 50), width=2)
# explosion burst
cx, cy = sx + 228, sy + 40
for r, col in ((26, (255, 140, 40)), (18, (255, 200, 60)), (10, (255, 240, 150))):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
d.line([cx - 34, cy - 8, cx - 18, cy - 4], fill=(120, 120, 120), width=2)
d.line([cx + 20, cy - 22, cx + 30, cy - 34], fill=(120, 120, 120), width=2)
# drone silhouette
dx, dy = sx + 96, sy + 16
d.ellipse([dx - 22, dy - 3, dx + 22, dy + 5], fill=(40, 40, 44))
d.ellipse([dx - 34, dy - 6, dx - 18, dy - 2], fill=(40, 40, 44))
d.ellipse([dx + 18, dy - 6, dx + 34, dy - 2], fill=(40, 40, 44))
d.line([dx - 8, dy + 5, dx - 14, dy + 12], fill=(40, 40, 44), width=2)
d.text((sx + 6, sy + 74), "SCENE 1 \u00b7 KUWAIT", font=font(FB, 9), fill=(60, 60, 60))

# ---------------------------------------------------------------- numbers strip
NUMBERS = [
    ("800,000+", "POWER OUT \u00b7 US STORMS"),
    ("31", "KILLED \u00b7 CAIRO FIRE"),
    ("12,000", "EBOLA CASES \u00b7 DR CONGO"),
    ("40%", "TOP TARIFF \u00b7 CHINA"),
    ("77,000", "UK NET MIGRATION"),
    ("1,000,000", "SPACEX SATELLITES"),
    ("13 + 13", "DEAD + MISSING \u00b7 BOGOR"),
    ("11,000", "JOBS AT RISK \u00b7 POUNDLAND"),
]
nx, ny, nw, nh = 14, 222, 121, 36
nf, lf = font(FB, 14), font(FB, 8)
for i, (num, lab) in enumerate(NUMBERS):
    x = nx + i * (nw + 4)
    d.rectangle([x, ny, x + nw, ny + nh], fill=SLATE)
    d.text((x + nw // 2, ny + 3), num, font=nf, fill=WHITE, anchor="ma")
    d.text((x + nw // 2, ny + 21), lab, font=lf, fill=(205, 210, 220), anchor="ma")

# ---------------------------------------------------------------- drawn scenes
def scene_tariffs(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 200, 224))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(44, 90, 130))
    d.rectangle([x + 20, y + h - 44, x + w - 20, y + h - 16], fill=(70, 70, 74))
    for i, col in enumerate(((200, 60, 50), (230, 180, 60), (60, 140, 90), (200, 60, 50))):
        cx0 = x + 30 + i * 62
        d.rectangle([cx0, y + 8, cx0 + 54, y + 30], fill=col)
    d.text((x + w - 52, y + 34), "40%", font=font(FB, 22), fill=RED)
    d.text((x + 8, y + h - 14), "CONTAINER SHIP", font=font(FB, 8), fill=WHITE)

def scene_ukraine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 38, 58))
    for bx, bh in ((8, 30), (34, 44), (66, 26), (96, 40)):
        d.rectangle([x + bx, y + h - bh, x + bx + 24, y + h], fill=(70, 76, 92))
    d.ellipse([x + w - 46, y + 8, x + w - 18, y + 36], fill=(240, 220, 140))
    d.line([x + 40, y + 6, x + 90, y + 34], fill=(255, 160, 60), width=3)
    d.line([x + 120, y + 4, x + 170, y + 30], fill=(255, 160, 60), width=3)
    d.ellipse([x + w - 60, y + h - 26, x + w - 34, y + h], fill=(90, 160, 220))
    d.text((x + 8, y + h - 14), "MISSILES OVER KYIV", font=font(FB, 8), fill=WHITE)

def scene_jazan(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 200, 150))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(120, 100, 80))
    for tx in (30, 90, 150, 210):
        d.rectangle([x + tx, y + 22, x + tx + 22, y + h - 20], fill=(90, 88, 84))
        d.polygon([(x + tx, y + 22), (x + tx + 22, y + 22), (x + tx + 11, y + 8)],
                  fill=(70, 68, 64))
    d.ellipse([x + 250, y + 10, x + 290, y + 46], fill=(255, 120, 30))
    d.ellipse([x + 262, y + 20, x + 278, y + 36], fill=(255, 220, 80))
    d.text((x + 8, y + h - 14), "JAZAN REFINERY FIRE", font=font(FB, 8), fill=WHITE)

def scene_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 205, 190))
    d.rectangle([x + 16, y + 26, x + 70, y + h - 12], fill=(140, 132, 118))
    d.polygon([(x + 70, y + 26), (x + 100, y + 44), (x + 70, y + h - 12)],
              fill=(110, 102, 88))
    d.rectangle([x + 120, y + 36, x + 180, y + h - 12], fill=(150, 142, 128))
    for sx0 in (150, 210, 260):
        d.ellipse([x + sx0, y + 6, x + sx0 + 34, y + 30], fill=(120, 118, 112))
    d.text((x + 8, y + h - 14), "GAZA \u00b7 STRIKES CONTINUE", font=font(FB, 8), fill=(50, 50, 48))

def scene_storm(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 104, 128))
    d.ellipse([x + 20, y + 8, x + 90, y + 34], fill=(50, 56, 68))
    d.ellipse([x + 70, y + 2, x + 150, y + 30], fill=(60, 66, 80))
    d.polygon([(x + 110, y + 32), (x + 96, y + 58), (x + 112, y + 58),
               (x + 98, y + h - 8)], fill=(255, 220, 60))
    for rx in (30, 60, 200, 230, 260, 290):
        d.line([x + rx, y + 40, x + rx - 6, y + 56], fill=(180, 200, 230), width=2)
    d.line([x + 170, y + 44, x + 170, y + h], fill=(40, 40, 44), width=3)
    d.line([x + 150, y + 50, x + 190, y + 50], fill=(40, 40, 44), width=2)
    d.text((x + 8, y + h - 14), "STORM \u00b7 POWER OUT", font=font(FB, 8), fill=WHITE)

def scene_cairo(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 190))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(80, 78, 74))
    d.rectangle([x + 60, y + 30, x + 200, y + 52], fill=(200, 90, 40))
    d.rectangle([x + 200, y + 36, x + 240, y + 52], fill=(180, 60, 30))
    d.ellipse([x + 84, y + 52, x + 106, y + 68], fill=(30, 30, 32))
    d.ellipse([x + 210, y + 52, x + 232, y + 68], fill=(30, 30, 32))
    d.ellipse([x + 250, y + 6, x + 296, y + 44], fill=(255, 130, 30))
    d.ellipse([x + 262, y + 16, x + 284, y + 34], fill=(255, 210, 70))
    d.text((x + 8, y + h - 14), "RING ROAD TANKER FIRE", font=font(FB, 8), fill=WHITE)

def scene_ibiza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 220))
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(30, 90, 140))
    d.polygon([(x + 60, y + 34), (x + 200, y + 34), (x + 180, y + 52),
               (x + 80, y + 52)], fill=(60, 60, 66))
    d.rectangle([x + 96, y + 12, x + 140, y + 34], fill=(90, 90, 96))
    d.ellipse([x + 220, y + h - 34, x + 250, y + h - 14], fill=(255, 120, 60))
    d.ellipse([x + 232, y + h - 30, x + 238, y + h - 18], fill=(255, 255, 255))
    d.text((x + 8, y + h - 14), "TANKER CAPSIZES", font=font(FB, 8), fill=WHITE)

def scene_ebola(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 228, 220))
    cx, cy = x + 70, y + 34
    for ang in range(0, 360, 30):
        import math
        ex = cx + 26 * math.cos(math.radians(ang))
        ey = cy + 26 * math.sin(math.radians(ang))
        d.line([cx, cy, ex, ey], fill=(120, 40, 40), width=3)
        d.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=(120, 40, 40))
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(150, 50, 50))
    d.rectangle([x + 200, y + 8, x + 300, y + 60], fill=(255, 255, 255),
                outline=(150, 50, 50), width=2)
    d.text((x + 210, y + 14), "12,000", font=font(FB, 20), fill=(150, 50, 50))
    d.text((x + 210, y + 40), "CASES", font=font(FB, 11), fill=(150, 50, 50))
    d.text((x + 8, y + h - 14), "EBOLA \u00b7 DR CONGO", font=font(FB, 8), fill=(90, 40, 40))

def scene_kim(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 210, 225))
    d.polygon([(x, y + h), (x + 90, y + 12), (x + 180, y + h)], fill=(90, 100, 110))
    d.polygon([(x + 150, y + h), (x + 250, y + 22), (x + w, y + h)], fill=(70, 80, 92))
    d.rectangle([x + 228, y + 8, x + 238, y + 34], fill=(200, 200, 205))
    d.polygon([(x + 228, y + 8), (x + 233, y - 2), (x + 238, y + 8)], fill=(179, 32, 44))
    d.line([x + 240, y + 20, x + 270, y + 30], fill=(180, 180, 180), width=2)
    d.text((x + 8, y + h - 14), "NUCLEAR SITES TOUR", font=font(FB, 8), fill=WHITE)

def scene_astronaut(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 36))
    for sx0, sy0 in ((20, 10), (80, 22), (150, 8), (220, 16), (280, 10), (40, 40), (300, 44)):
        d.ellipse([x + sx0, y + sy0, x + sx0 + 3, y + sy0 + 3], fill=WHITE)
    d.ellipse([x + 40, y + 26, x + 120, y + 46], fill=(200, 200, 210))
    d.rectangle([x + 120, y + 30, x + 190, y + 42], fill=(160, 160, 170))
    d.rectangle([x + 190, y + 26, x + 240, y + 46], fill=(200, 200, 210))
    d.ellipse([x + 260, y + 30, x + 280, y + 50], fill=(255, 255, 255))
    d.ellipse([x + 266, y + 36, x + 274, y + 44], fill=(120, 160, 220))
    d.ellipse([x + 40, y + h - 30, x + w - 40, y + h + 30], fill=(50, 110, 180))
    d.rectangle([x + 1, y + h, x + w - 1, y + h + 30], fill=CARD)
    d.text((x + 8, y + h - 14), "TIANGONG STATION", font=font(FB, 8), fill=WHITE)

def scene_spacex(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 20, 44))
    for sx0, sy0 in ((16, 12), (60, 30), (110, 8), (180, 20), (240, 10), (300, 26), (90, 44)):
        d.ellipse([x + sx0, y + sy0, x + sx0 + 3, y + sy0 + 3], fill=WHITE)
    d.ellipse([x + 20, y + 6, x + 300, y + 62], outline=(90, 140, 200), width=2)
    d.ellipse([x + 60, y + 16, x + 260, y + 52], outline=(90, 140, 200), width=1)
    for px, py in ((70, 30), (150, 14), (230, 50), (190, 40), (260, 24)):
        d.rectangle([x + px, y + py, x + px + 14, y + py + 6], fill=(200, 210, 230))
        d.rectangle([x + px - 6, y + py + 1, x + px, y + py + 5], fill=(90, 140, 200))
        d.rectangle([x + px + 14, y + py + 1, x + px + 20, y + py + 5], fill=(90, 140, 200))
    d.text((x + 8, y + h - 14), "1,000,000 SATELLITES", font=font(FB, 8), fill=WHITE)

# (region, scene fn, title, detail, source)
PANELS = [
    ("NORTH AMERICA", scene_tariffs,
     "US proposes tariffs on 14 partners",
     "Rates up to 40% on China; EU, Japan reject the reasoning", "REUTERS"),
    ("EUROPE / ASIA", scene_ukraine,
     "Russia fires missiles, drones overnight",
     "At least 3 killed; Kyiv says 87 downed; Trump urges pullback", "AP"),
    ("MIDDLE EAST", scene_jazan,
     "Houthis hit Saudi Jazan refinery",
     "1 Nepali worker killed; fire halts some operations", "AL JAZEERA"),
    ("MIDDLE EAST", scene_gaza,
     "Israeli strikes kill about 9 in Gaza",
     "19 dead in 48 hours despite the ceasefire", "BBC"),
    ("NORTH AMERICA", scene_storm,
     "Thanksgiving storms cut power to 800,000+",
     "1,000+ flights hit; Macy's 100th parade postponed to Sat", "NPR"),
    ("AFRICA", scene_cairo,
     "Cairo fuel tanker fire kills 31",
     "21 hurt on Ring Road; 21-year-old driver detained", "REUTERS"),
    ("EUROPE", scene_ibiza,
     "Diesel tanker capsizes off Ibiza",
     "1 crew dead, 17 rescued; up to 7,000 t of diesel aboard", "EURONEWS"),
    ("AFRICA", scene_ebola,
     "DR Congo Ebola cases pass 12,000",
     "About 5,900 deaths; second-largest outbreak on record", "AFP"),
    ("ASIA", scene_kim,
     "Kim tours nuclear sites, vows more weapons",
     "Pledges wider tactical nuclear use", "AP"),
    ("ASIA / SPACE", scene_astronaut,
     "First Pakistani astronaut reaches Tiangong",
     "Zeeshan Ali begins a 5-day science mission", "SCMP"),
    ("NORTH AMERICA / SPACE", scene_spacex,
     "FCC approves up to 1,000,000 SpaceX satellites",
     "Musk pledges shares to every US child (pledge reported)", "CNBC"),
]

PX = [14, 348, 682]
PW = [326, 326, 328]
PY = [264, 400, 536, 672]
PH = 130
tf, df, rf = font(FB, 12), font(FR, 10), font(FB, 8)
for idx, (region, fn, title, detail, src) in enumerate(PANELS):
    row, col = divmod(idx, 3)
    x, y, w = PX[col], PY[row], PW[col]
    d.rectangle([x, y, x + w, y + PH], fill=CARD, outline=BORDER)
    fn(x + 1, y + 1, w - 2, 66)
    d.rectangle([x + 1, y + 1, x + 118, y + 15], fill=NAVY)
    d.text((x + 6, y + 3), region, font=font(FB, 8), fill=WHITE)
    # Navy badge behind the story number, matching the region badge: the
    # number was drawn in white straight onto light scene skies (e.g. the
    # pale-blue tariffs sky), where it was nearly invisible, breaking the
    # 1-12 cross-reference to the world-map dots.
    d.rectangle([x + w - 31, y + 1, x + w - 1, y + 15], fill=NAVY)
    d.text((x + w - 26, y + 3), str(idx + 2), font=font(FB, 10), fill=WHITE)
    ty = y + 71
    for ln in wrap(d, title, tf, w - 12)[:2]:
        d.text((x + 6, ty), ln, font=tf, fill=INK)
        ty += 14
    d.text((x + 6, ty), trunc(d, detail, df, w - 12), font=df, fill=MUTED)
    d.text((x + 6, y + PH - 13), "SOURCE: " + src, font=rf, fill=(120, 60, 60))

# ---------------------------------------------------------------- world map cell (row 4, col 3)
mx, my, mw, mh = PX[2], PY[3], PW[2], PH
d.rectangle([mx, my, mx + mw, my + mh], fill=CARD, outline=BORDER)
d.text((mx + 8, my + 4), "WORLD MAP \u2014 TOP STORIES", font=font(FB, 11), fill=NAVY)
map_x, map_y, map_w, map_h = mx + 4, my + 20, mw - 8, 92
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(190, 214, 232))
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-80, 32), (-90, 21), (-97, 16), (-105, 20),
     (-115, 28), (-125, 40), (-150, 60)],
    [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-50, -30),
     (-65, -40), (-70, -50), (-75, -30), (-80, -15)],
    [(-10, 36), (0, 44), (-5, 48), (5, 58), (10, 60), (20, 70), (30, 70),
     (40, 68), (30, 60), (25, 55), (15, 45), (20, 40), (10, 38), (0, 36)],
    [(-17, 15), (-10, 30), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
     (51, 10), (40, -5), (35, -20), (20, -35), (15, -30), (12, -18), (8, 4), (-8, 5)],
    [(40, 68), (60, 70), (80, 73), (110, 76), (140, 72), (160, 66), (170, 60),
     (160, 55), (140, 45), (130, 42), (127, 35), (120, 30), (110, 20), (105, 10),
     (100, 8), (95, 15), (90, 22), (80, 15), (75, 8), (70, 20), (60, 25),
     (50, 30), (43, 35), (40, 45)],
    [(113, -22), (125, -14), (135, -12), (142, -11), (150, -22), (153, -27),
     (150, -37), (140, -38), (130, -32), (120, -34), (113, -30)],
]
for poly in CONTINENTS:
    pts = [(map_x + (lon + 180) / 360 * map_w,
            map_y + (90 - lat) / 180 * map_h) for lon, lat in poly]
    d.polygon(pts, fill=(150, 170, 130))
DOTS = [(47.5, 29.3), (-77, 39), (30.5, 50.4), (42.5, 16.9), (34.5, 31.5),
        (-74, 40.7), (31.2, 30.0), (1.4, 39.0), (23, -2), (125.8, 39),
        (116, 40), (-80.5, 28.5)]
for i, (lon, lat) in enumerate(DOTS, start=1):
    px = map_x + (lon + 180) / 360 * map_w
    py = map_y + (90 - lat) / 180 * map_h
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=WHITE, width=1)
    d.text((px, py - 1), str(i), font=font(FB, 8), fill=WHITE, anchor="mm")
d.text((mx + 8, my + mh - 13), "Dots 1\u201312 = the 12 drawn stories above",
       font=font(FR, 9), fill=MUTED)

# ---------------------------------------------------------------- more stories strips
STRIPS = [
    ("EUROPE", "ECB picks Spain's Pablo Hernandez de Cos as next president; first Spaniard in the job"),
    ("AFRICA", "Cheaper twice-yearly HIV jab lenacapavir reaches Africa; nearly 100% effective"),
    ("NORTH AMERICA", "Nasdaq nears bear market as AI stocks sell off; Nvidia faces governance scrutiny"),
    ("NORTH AMERICA", "Jensen Huang returns as Nvidia CEO; US officials divided over spying claims"),
    ("NORTH AMERICA", "Huawei guilty of stealing US trade secrets on 10 of 12 counts; racketeering acquitted"),
    ("SPACE", "Europe's Hera releases close-ups of Dimorphos: stadium-sized crater, 4 years after DART"),
    ("NORTH AMERICA", "Pig kidney patient Molly Falco marks over a year off dialysis"),
    ("EUROPE", "Poundland collapses into administration; 11,000 jobs at risk"),
    ("EUROPE", "UK net migration falls to 77,000, lowest since 1997 excluding the pandemic"),
    ("EUROPE", "EU leaders clash over ~\u20ac2tn long-term budget; no deal, talks resume 17 Dec"),
    ("MIDDLE EAST", "Netanyahu trial: judges suggest prosecutors drop the bribery charge (Case 4000)"),
    ("OCEANIA", "Solomon Islands names Australia its main security partner, rules out foreign bases"),
    ("ASIA", "Flooded illegal gold mine in Bogor kills 13, 13 missing; 26 trapped ~100 m underground"),
    ("LATIN AMERICA", "Colombia police free 76 supermarket hostages in Cartagena; 1 hostage-taker killed"),
    ("ASIA", "Bangkok explosion at Bangchak refinery injures 9, 3 critically; residents urged to leave"),
    ("MIDDLE EAST", "Iraq court: Baghdad can oversee Kurdistan oil; 2 border crossings closed; protests"),
    ("EUROPE", "UK cold snap squeezes power: system margin shortfall over 2.7 GW on Thursday afternoon"),
    ("EUROPE", "Norse Atlantic Airways suspends all flights, warns it may file for bankruptcy"),
    ("ASIA", "Bank of Korea raises rate to 3.25%, highest in two years"),
    ("LATIN AMERICA", "Venezuela to repeal law barring opponents from politics; Gonzalez to return"),
    ("ASIA", "Myanmar rejects parts of ICJ genocide ruling on the Rohingya"),
    ("EUROPE", "US-backed group strikes deal for sanctioned Lukoil's overseas assets"),
    ("MIDDLE EAST", "Iran crude export revenue projected to hit zero by mid-December under US blockade"),
    ("ASIA", "Hong Kong marks one year since the Wang Fuk Court fire killed 168"),
    ("ASIA", "Nepal begins declaring missing flood victims dead; process started for 213 missing Indians"),
    ("EUROPE", "Leaked data (BBC): at least 490,334 Russian soldiers dead; other count above 700,000 \u2014 estimates differ"),
]
sy0 = 808
d.text((14, sy0), "MORE FROM THURSDAY \u2014 26 STORIES, ALL DATED 26 NOV 2026",
       font=font(FB, 11), fill=NAVY)
d.rectangle([14, sy0 + 16, W - 14, sy0 + 17], fill=BORDER)
sf2 = font(FR, 11)
col_w = 488
row_h = 10.5
for i, (region, text) in enumerate(STRIPS):
    col = i % 2
    row = i // 2
    x = 14 + col * (col_w + 20)
    y = sy0 + 22 + row * row_h
    full = "\u2022 [" + region + "] " + text
    d.text((x, y), trunc(d, full, sf2, col_w), font=sf2, fill=INK)

# ---------------------------------------------------------------- bottom band: timeline + date check
by = 970
d.rectangle([14, by, 640, 1016], fill=NAVY)
d.text((22, by + 4), "TIMELINE \u2014 UTC DAYPARTS (NO CLOCK TIMES CLAIMED)",
       font=font(FB, 9), fill=GOLD)
TL = [("EARLY", "Overnight strikes reported"),
      ("MORNING", "More stories reported Thu"),
      ("AFTERNOON", "Power shortfall 2.7 GW"),
      ("EVENING", "More stories reported Thu")]
tx = 22
for label, txt in TL:
    d.text((tx, by + 18), label, font=font(FB, 10), fill=WHITE)
    d.text((tx, by + 32), txt, font=font(FR, 9), fill=(200, 205, 215))
    tx += 156
d.rectangle([648, by, W - 14, 1016], fill=(255, 246, 220), outline=RED, width=2)
d.text((658, by + 4), "DATE CHECK", font=font(FB, 11), fill=RED)
for j, ln in enumerate(wrap(d, "All 38 stories dated Thu 26 Nov 2026; figures cross-checked "
                             "against 2+ sources. Estimates labelled as estimates.",
                            font(FR, 10), 344)):
    d.text((658, by + 19 + j * 12), ln, font=font(FR, 10), fill=INK)

img.save(OUT, format="PNG", optimize=True)
print("saved", OUT, img.size)
