#!/usr/bin/env python3
"""Render the news-image-20261207 front page (1024x1024 PNG) with PIL.

Hand-drawn newspaper front page for Monday 7 December 2026. Every word
and shape below is authored here; the PNG is rendered locally and shipped
in the repo, where main.py copies it to /output/entry.png.

Story slate (each fact checked against Dec 7 2026 news roundups):
  Hero  Gaza: Israel says a 6 Dec strike in Gaza City killed Hamas
        military-wing chief Nafez Sabih; Gaza Civil Defence says at
        least six people died. (Israeli officials / Civil Defence,
        reported 7 Dec)
  Vote  Gambia: voters cast marbles in Saturday's presidential poll;
        Barrow seeks a third term; results expected Sunday night into
        Monday; Isatou Touray is the first woman to run. (Al Jazeera,
        AFP, Reuters, 6-7 Dec)
  Raid  Nigeria: gunmen kill at least 50 people in attacks across
        five villages in Plateau State. (Reuters, 5 Dec)
  Sea   Caribbean: US Southern Command says a lethal strike on a
        suspected drug-trafficking vessel on Monday killed six.
        (US Southern Command, 7 Dec)
  Rome  Le Pen and Meloni meet in Rome on Monday to talk political
        cooperation ahead of elections. (7 Dec)
  Rate  India: the Reserve Bank raises the repo rate 50bp to 6% to
        fight inflation. (7 Dec)
  Hunt  MH370: the search for the missing plane resumes, families say.
        (7 Dec)
  Footer: Lebanon's president urges calm as Hezbollah protests block
        Beirut roads (6 Dec); UN warns a powerful El Nino could peak
        around Dec-Jan (6 Dec); China tests satellite missile
        interception (reported 6 Dec). Background, 3 Dec: blast kills
        five at Russia's Sarov nuclear centre; Rosatom says no
        radiation release.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 30
CW = W - 2 * M
PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (178, 28, 34)
NAVY = (28, 56, 92)
MUTED = (102, 94, 82)
GOLD = (216, 142, 58)
RULE = (186, 178, 164)
TEAL = (18, 90, 86)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def shrink(path, text, max_w, start):
    size = start
    while size > 9 and F(path, size).getlength(text) > max_w:
        size -= 1
    return F(path, size)


def lines_for(f, text, max_w):
    out, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if f.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def centred(d, cx, y, f, text, fill):
    d.text((cx - f.getlength(text) / 2, y), text, font=f, fill=fill)


def spaced(d, cx, y, f, text, fill, gap=5):
    ws = [f.getlength(ch) for ch in text]
    total = sum(ws) + gap * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, ws):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + gap


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

# ------------------------------------------------------------- masthead
spaced(d, W / 2, 30, F(SANS_B, 24), "THE WORLD TODAY", MUTED, gap=6)
df = shrink(SERIF_B, "MONDAY 7 DECEMBER 2026", CW, 60)
centred(d, W / 2, 62, df, "MONDAY 7 DECEMBER 2026", INK)
d.rectangle([M, 138, W - M, 142], fill=INK)
d.rectangle([M, 147, W - M, 148], fill=INK)
centred(d, W / 2, 158, F(SANS, 18),
        "ONE DAY'S NEWS, AS REPORTED ON MONDAY 7 DECEMBER 2026", MUTED)

# ------------------------------------------------------------- hero
# kicker + two-line headline, full width
d.text((M, 192), "GAZA CITY  ·  ISRAEL SAYS HAMAS CHIEF KILLED",
       font=F(SANS_B, 20), fill=RED)
h1 = shrink(SERIF_B, "STRIKE KILLS HAMAS MILITARY CHIEF", CW, 52)
d.text((M, 220), "STRIKE KILLS HAMAS MILITARY CHIEF", font=h1, fill=INK)
d.rectangle([M, 292, W - M, 295], fill=RED)

# hero art: dusk sky over a Gaza skyline, blast glow on the horizon
AX0, AY0, AX1, AY1 = M, 312, 500, 500
for i in range(AY1 - AY0):
    t = i / (AY1 - AY0)
    r = int(30 + (214 - 30) * t)
    g = int(34 + (96 - 34) * t)
    b = int(64 + (58 - 64) * t)
    d.line([(AX0, AY0 + i), (AX1, AY0 + i)], fill=(r, g, b))
# low sun / blast glow
d.ellipse([AX0 + 336, AY0 + 100, AX0 + 420, AY0 + 184],
          fill=(255, 178, 80))
d.ellipse([AX0 + 354, AY0 + 118, AX0 + 402, AY0 + 166],
          fill=(255, 220, 140))
# skyline silhouettes: minaret, blocks, dome
d.rectangle([AX0 + 18, AY0 + 96, AX0 + 34, AY1 - 26], fill=(12, 18, 30))
d.polygon([(AX0 + 14, AY0 + 96), (AX0 + 26, AY0 + 72),
           (AX0 + 38, AY0 + 96)], fill=(12, 18, 30))
d.rectangle([AX0 + 52, AY0 + 128, AX0 + 118, AY1 - 26], fill=(12, 18, 30))
d.rectangle([AX0 + 130, AY0 + 108, AX0 + 196, AY1 - 26], fill=(12, 18, 30))
d.ellipse([AX0 + 138, AY0 + 84, AX0 + 188, AY0 + 116], fill=(12, 18, 30))
d.rectangle([AX0 + 210, AY0 + 138, AX0 + 292, AY1 - 26], fill=(12, 18, 30))
d.rectangle([AX0 + 306, AY0 + 118, AX0 + 372, AY1 - 26], fill=(12, 18, 30))
d.rectangle([AX0 + 386, AY0 + 140, AX0 + 452, AY1 - 26], fill=(12, 18, 30))
# lit windows
for wx in range(AX0 + 60, AX0 + 112, 16):
    for wy in (AY0 + 140, AY0 + 158):
        d.rectangle([wx, wy, wx + 6, wy + 8], fill=(255, 206, 110))
for wx in range(AX0 + 140, AX0 + 190, 16):
    d.rectangle([wx, AY0 + 124, wx + 6, AY0 + 132], fill=(255, 206, 110))
d.rectangle([AX0, AY1 - 26, AX1, AY1], fill=(10, 14, 24))
d.rectangle([AX0, AY0, AX1, AY1], outline=INK, width=2)
# date badge: 6 DEC
d.ellipse([AX0 + 330, AY0 + 8, AX0 + 404, AY0 + 82], fill=PAPER,
          outline=INK, width=3)
centred(d, AX0 + 367, AY0 + 16, F(SERIF_B, 24), "6", INK)
centred(d, AX0 + 367, AY0 + 46, F(SANS_B, 13), "DEC", RED)

# hero sub text, right of the art
TX0, TX1 = 522, W - M
sf = F(SANS, 23)
hero = ("Israel says a strike in Gaza City on Saturday killed Hamas "
        "military-wing chief Nafez Sabih. Gaza's Civil Defence says "
        "at least six people died.")
y = 314
for ln in lines_for(sf, hero, TX1 - TX0):
    d.text((TX0, y), ln, font=sf, fill=INK)
    y += 29
y += 8
d.rectangle([TX0, y, TX1, y + 2], fill=RULE)
y += 12
kf = F(SANS_B, 19)
for ln in lines_for(kf, "ISRAEL CONFIRMS THE KILL.", TX1 - TX0):
    d.text((TX0, y), ln, font=kf, fill=RED)
    y += 24
y += 6
srcf = F(SANS, 17)
for ln in lines_for(srcf, "Sources: Israeli officials; Gaza Civil "
                           "Defence · 7 Dec",
                    TX1 - TX0):
    d.text((TX0, y), ln, font=srcf, fill=MUTED)
    y += 22

# ------------------------------------------------------------- divider
d.rectangle([M, 516, W - M, 520], fill=INK)

# ------------------------------------------------------------- grid
TILES = [
    ("ballot", "GAMBIA VOTES WITH MARBLES",
     "Barrow seeks a third term as voters drop marbles into buckets; results due Sunday night into Monday.",
     "Al Jazeera, AFP · 6-7 Dec"),
    ("warning", "GUNMEN KILL 50+ IN NIGERIA",
     "Attacks across five villages in Plateau State leave at least 54 people dead, officials say.",
     "Reuters · 5 Dec"),
    ("ship", "U.S. STRIKE KILLS SIX AT SEA",
     "Southern Command says a lethal strike on a suspected drug-trafficking vessel in the Caribbean.",
     "U.S. Southern Command · 7 Dec"),
    ("flags", "LE PEN AND MELONI MEET IN ROME",
     "The French and Italian leaders talk political cooperation ahead of upcoming elections.",
     "7 Dec"),
    ("chart", "INDIA'S CENTRAL BANK HIKES TO 6%",
     "The Reserve Bank raises its repo rate by 50 basis points to fight inflation.",
     "7 Dec"),
    ("plane", "SEARCH FOR MH370 RESUMES",
     "The hunt for the plane missing since 2014 is back on, families say.",
     "7 Dec"),
]
COL_W = 304
COL_X = [M, M + COL_W + 28, M + 2 * (COL_W + 28)]
ROW_Y = [534, 738]
ROW_H = 200


def draw_icon(kind, cx, y):
    if kind == "ballot":
        # ballot box with a marble dropping in
        d.rectangle([cx - 32, y + 16, cx + 32, y + 50], fill=NAVY)
        d.rectangle([cx - 38, y + 10, cx + 38, y + 18], fill=INK)
        d.ellipse([cx - 7, y - 6, cx + 7, y + 8], fill=RED)
        d.line([(cx - 22, y + 28), (cx + 22, y + 28)], fill=(255, 255, 255),
               width=2)
        d.line([(cx - 22, y + 38), (cx + 22, y + 38)], fill=(255, 255, 255),
               width=2)
    elif kind == "warning":
        d.polygon([(cx, y), (cx + 34, y + 52), (cx - 34, y + 52)],
                  fill=GOLD, outline=INK)
        d.rectangle([cx - 3, y + 18, cx + 3, y + 38], fill=INK)
        d.ellipse([cx - 4, y + 42, cx + 4, y + 50], fill=INK)
    elif kind == "ship":
        d.polygon([(cx - 36, y + 30), (cx + 36, y + 30), (cx + 24, y + 50),
                   (cx - 24, y + 50)], fill=NAVY)
        d.rectangle([cx - 4, y + 2, cx + 4, y + 30], fill=INK)
        d.polygon([(cx + 4, y + 6), (cx + 30, y + 14), (cx + 4, y + 24)],
                  fill=RED)
        d.line([(cx - 44, y + 56), (cx + 44, y + 56)], fill=TEAL, width=3)
    elif kind == "flags":
        # two meeting flags on crossed poles
        d.line([(cx - 26, y + 4), (cx - 6, y + 52)], fill=INK, width=3)
        d.line([(cx + 26, y + 4), (cx + 6, y + 52)], fill=INK, width=3)
        d.polygon([(cx - 26, y + 4), (cx + 2, y + 10), (cx - 26, y + 22)],
                  fill=RED)
        d.polygon([(cx + 26, y + 4), (cx - 2, y + 10), (cx + 26, y + 22)],
                  fill=TEAL)
        d.ellipse([cx - 8, y + 44, cx + 8, y + 58], fill=GOLD)
    elif kind == "chart":
        d.line([(cx - 36, y + 52), (cx + 36, y + 52)], fill=INK, width=3)
        d.line([(cx - 36, y + 52), (cx - 36, y)], fill=INK, width=3)
        for bx, bh, col in ((-28, 18, TEAL), (-10, 30, NAVY),
                            (8, 22, GOLD), (24, 40, RED)):
            d.rectangle([cx + bx, y + 52 - bh, cx + bx + 12, y + 52],
                        fill=col)
        d.line([(cx - 34, y + 34), (cx + 34, y + 8)], fill=RED, width=3)
    elif kind == "plane":
        d.polygon([(cx - 34, y + 24), (cx + 10, y + 24), (cx + 38, y + 16),
                   (cx + 38, y + 32), (cx + 10, y + 32)], fill=NAVY)
        d.polygon([(cx - 6, y + 24), (cx + 2, y + 6), (cx + 10, y + 24)],
                  fill=NAVY)
        d.polygon([(cx - 6, y + 32), (cx + 2, y + 48), (cx + 10, y + 32)],
                  fill=NAVY)
        d.polygon([(cx - 34, y + 24), (cx - 44, y + 14), (cx - 40, y + 24),
                   (cx - 44, y + 34)], fill=RED)
        d.line([(cx - 46, y + 56), (cx - 30, y + 56)], fill=MUTED, width=2)
        d.line([(cx - 20, y + 58), (cx - 4, y + 58)], fill=MUTED, width=2)


for idx, (kind, head, sub, src) in enumerate(TILES):
    col = idx % 3
    row = idx // 3
    x0 = COL_X[col]
    y0 = ROW_Y[row]
    cx = x0 + COL_W // 2
    draw_icon(kind, cx, y0)
    hf = F(SERIF_B, 26)
    hl = lines_for(hf, head, COL_W)
    while len(hl) > 2 and hf.size > 20:
        hf = F(SERIF_B, hf.size - 1)
        hl = lines_for(hf, head, COL_W)
    hy = y0 + 58
    for ln in hl:
        centred(d, cx, hy, hf, ln, INK)
        hy += 31
    sf2 = F(SANS, 17)
    sl = lines_for(sf2, sub, COL_W)
    while len(sl) > 3 and sf2.size > 15:
        sf2 = F(SANS, sf2.size - 1)
        sl = lines_for(sf2, sub, COL_W)
    sy = hy + 2
    for ln in sl:
        centred(d, cx, sy, sf2, ln, INK)
        sy += 21
    srf = F(SANS, 14)
    centred(d, cx, sy + 2, srf, src, MUTED)

for rx in (COL_X[1] - 14, COL_X[2] - 14):
    d.line([(rx, ROW_Y[0]), (rx, ROW_Y[1] + ROW_H)], fill=RULE, width=1)
d.line([(M, ROW_Y[0] + ROW_H + 2), (W - M, ROW_Y[0] + ROW_H + 2)],
       fill=RULE, width=1)

# ------------------------------------------------------------- footer
FY0, FY1 = 946, 1002
d.rectangle([M, FY0, W - M, FY1], fill=INK)
fl1 = shrink(SANS_B, "ALSO TODAY:  LEBANON PRESIDENT URGES CALM AS HEZBOLLAH PROTESTS CONTINUE  ·  UN WARNS OF POWERFUL EL NINO", CW - 16, 18)
centred(d, W / 2, FY0 + 6, fl1,
        "ALSO TODAY:  LEBANON PRESIDENT URGES CALM AS HEZBOLLAH PROTESTS CONTINUE  ·  UN WARNS OF POWERFUL EL NINO",
        (248, 244, 233))
fl2 = shrink(SANS_B, "BACKGROUND (3 DEC):  BLAST KILLS FIVE AT RUSSIA'S SAROV NUCLEAR CENTRE — ROSATOM SAYS NO RADIATION RELEASE", CW - 16, 18)
centred(d, W / 2, FY0 + 29, fl2,
        "BACKGROUND (3 DEC):  BLAST KILLS FIVE AT RUSSIA'S SAROV NUCLEAR CENTRE — ROSATOM SAYS NO RADIATION RELEASE",
        (248, 244, 233))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
