#!/usr/bin/env python3
"""Draw the V3 'briefing' poster for make.fun news-image-20261126.

Layout: a news briefing, not a dense newspaper front page.
  masthead -> meta line -> one BIG lead story (tariffs, with a big "14"
  stat panel) -> two bands of region columns -> an ALSO IN BRIEF strip
  -> a market ticker -> footer.
26 verified stories from 26 November 2026 (see STORIES.md), 9 region tags.
Deterministic: fixed strings, fixed geometry, no randomness.
Run: python3 draw_briefing.py  (writes entry/entry.png)
"""

import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 34
CONTENT_W = W - 2 * MARGIN  # 956

PAPER = (248, 244, 236)
INK = (28, 28, 28)
NAVY = (20, 33, 61)
RED = (180, 35, 24)
GRAY = (102, 102, 102)
LINE = (198, 188, 168)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)

ME = (14, 116, 144)      # middle east: teal
EU = (29, 78, 216)       # europe: blue
ASIA_C = (21, 128, 61)   # asia: green
AMER = (109, 40, 217)    # americas + sport: purple
ALSO = (180, 83, 9)      # also in brief: amber

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSans-Bold.ttf", 40)
F_DATE = font("DejaVuSans-Bold.ttf", 20)
F_DATE_SM = font("DejaVuSans.ttf", 13)
F_META = font("DejaVuSans-Bold.ttf", 12)
F_META_SM = font("DejaVuSans.ttf", 11)
F_KICK = font("DejaVuSans-Bold.ttf", 14)
F_LEAD = font("DejaVuSans-Bold.ttf", 38)
F_DEK = font("DejaVuSans.ttf", 16)
F_DATELINE = font("DejaVuSans.ttf", 11)
F_SEC = font("DejaVuSans-Bold.ttf", 16)
F_CHIP = font("DejaVuSans-Bold.ttf", 13)
F_ITEM_H = font("DejaVuSans-Bold.ttf", 13)
F_ITEM_B = font("DejaVuSans.ttf", 11)
F_BIG = font("DejaVuSans-Bold.ttf", 72)
F_PANEL_H = font("DejaVuSans-Bold.ttf", 14)
F_PANEL_B = font("DejaVuSans.ttf", 12)
F_ALSO = font("DejaVuSans.ttf", 11)
F_TICK = font("DejaVuSansMono-Bold.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 10)

# (headline, body) — headlines fit one line, bodies at most two lines.
MIDDLE_EAST = [
    ("Israel kills 9 in Gaza, incl. Hamas minister",
     "Strike on Deir al-Balah kills deputy education minister Khaled Abu Nada "
     "and his wife; 3rd straight night of attacks."),
    ("Houthi drone hits Riyadh tower again",
     "Tallest tower in Riyadh struck a second time in under a week; "
     "11 people wounded."),
    ("Houthis hit Saudi's biggest refinery",
     "Attack claimed on the kingdom's largest refinery; Brent crude $94.81 "
     "(+0.2%), US crude $84.24."),
    ("Gulf economies to shrink 4.8% in 2026",
     "IMF projection; Qatar contracts 15.6% as the Iran war squeezes the "
     "region. Houthis now ~60 km from Aden."),
]

EUROPE = [
    ("Trump + Rutte warn Russia: don't expand war",
     "Joint statement after Mar-a-Lago talks; Ukraine and Iran wars top the "
     "agenda, plus defence spending."),
    ("Merz: Russia an 'escalating' threat",
     "German chancellor defends higher defence spending and continued "
     "support for Ukraine."),
    ("Ukraine hits Savasleyka airbase",
     "Strike damages five Russian military aircraft used in attacks on "
     "Ukrainian targets."),
    ("Zelenskyy hits out at Hegseth",
     "Criticises the Pentagon chief for not authorising Patriot missiles "
     "despite critical shortages."),
]

ASIA = [
    ("Asia shares rebound",
     "Nikkei 57,499 (+0.9%), Kospi 4,711 (+0.3%), Taiex +2.5%, Hang Seng "
     "22,374 (+1.9%); Shanghai flat."),
    ("US chip curbs hit Chinese AI",
     "Distillation crackdown slows Z.AI; GLM-5.5 flagship delayed and "
     "Moonshot release cycles could double."),
    ("Indonesia mine: 13 dead, 13 trapped",
     "Rescuers resume the search at an illegal gold mine in West Java after "
     "13 are confirmed dead."),
    ("Bangladesh garment wages +36%",
     "Government announces a big pay rise for the country's garment "
     "workers."),
]

AMERICAS = [
    ("Rams 26, Packers 13 — first Thanksgiving Eve game",
     "Blake Corum runs 184 yards on 32 carries; Rams improve to 7-4 on a "
     "five-game win streak."),
    ("Thanksgiving tripleheader",
     "Bears-Lions, Eagles-Cowboys, Chiefs-Bills; Mahomes vs Allen XI — "
     "Bills 9-1, Chiefs 8-2."),
    ("US markets shut for Thanksgiving",
     "Q3 growth revised up to 4.3%; the Fed's core inflation gauge hits "
     "3.3%."),
    ("US-led group buys Lukoil's global arm",
     "Todd Boehly consortium agrees to acquire the sanctioned Russian oil "
     "giant's international business."),
]

ALSO_LEFT = [
    "Mecca alliance: Pakistan, Saudi, Turkey meet in Islamabad Nov 27–28",
    "Lebanon plans a second international airport",
    "Sudan: drone strikes in Blue Nile kill 19 civilians",
    "Ramaphosa wins court case over cash-theft probe",
    "Italy fights Henkel closure: 102 jobs at Ferentino",
]
ALSO_RIGHT = [
    "Turkey probes ex-banking chief Kavcioglu",
    "Qatar GP goes ahead; Jason Derulo plays Sunday",
    "Kyiv mall hit by Russian missiles; 7 injured",
    "34 nations: stop tear gas in Ukraine war",
]

TICKER_L1 = ("NIKKEI 57,499 +0.9%    KOSPI 4,711 +0.3%    TAIEX +2.5%    "
             "HANG SENG 22,374 +1.9%    SHANGHAI 3,475 -0.0%")
TICKER_L2 = ("BRENT $94.81 +0.2%    GOLD $3,602 +1.9%    BITCOIN $60,836 +0.8%    "
             "EUR/USD 1.0973    USD/JPY 159.14")


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_chip(draw, x, y, w, color, label):
    draw.rectangle([x, y, x + w, y + 26], fill=color)
    draw.text((x + 10, y + 5), label, font=F_CHIP, fill=WHITE)


def draw_item(draw, x, y, w, color, headline, body):
    """One briefing item in a fixed 52 px slot. Headline 1 line, body <= 2."""
    head_lines = wrap(draw, headline, F_ITEM_H, w - 12)
    assert len(head_lines) == 1, f"headline wraps: {headline!r}"
    body_lines = wrap(draw, body, F_ITEM_B, w - 12)
    assert len(body_lines) <= 2, f"body too long: {body!r}"
    draw.rectangle([x, y + 2, x + 3, y + 46], fill=color)
    tx = x + 12
    draw.text((tx, y), head_lines[0], font=F_ITEM_H, fill=INK)
    by = y + 18
    for i, line in enumerate(body_lines):
        draw.text((tx, by + i * 15), line, font=F_ITEM_B, fill=(74, 74, 74))
    return 52


def draw_band(draw, y, left, right):
    """A band: two region columns, 4 items each. Returns the next y."""
    col_w = (CONTENT_W - 36) // 2  # 460 each, 36 gutter
    x0 = MARGIN
    x1 = MARGIN + col_w + 36
    for (x, color, label, items) in (
        (x0, left[0], left[1], left[2]),
        (x1, right[0], right[1], right[2]),
    ):
        draw_chip(draw, x, y, col_w, color, label)
        iy = y + 34
        for headline, body in items:
            draw_item(draw, x, iy, col_w, color, headline, body)
            iy += 52
    return y + 34 + 4 * 52 + 8


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 68], fill=NAVY)
    d.text((MARGIN, 12), "THE WORLD BRIEFING", font=F_MAST, fill=WHITE)
    d.text((W - MARGIN, 10), "THURSDAY", font=F_DATE_SM, fill=(180, 196, 220),
           anchor="ra")
    d.text((W - MARGIN, 28), "26 NOVEMBER 2026", font=F_DATE, fill=WHITE,
           anchor="ra")

    # --- meta line -----------------------------------------------------
    d.text((MARGIN, 74),
           "26 STORIES  •  9 REGIONS  •  ALL EVENTS THURSDAY 26 NOVEMBER 2026",
           font=F_META, fill=NAVY)
    d.text((W - MARGIN, 75), "SOURCES: REUTERS / AP / BBC",
           font=F_META_SM, fill=GRAY, anchor="ra")
    d.line([MARGIN, 96, W - MARGIN, 96], fill=RED, width=3)

    # --- lead story ----------------------------------------------------
    ly = 104
    d.text((MARGIN, ly), "LEAD — TRADE", font=F_KICK, fill=RED)
    head = "US HITS 14 PARTNERS WITH NEW TARIFFS"
    head_lines = wrap(d, head, F_LEAD, 616)
    assert len(head_lines) == 2, f"lead headline wraps to {len(head_lines)}"
    for i, line in enumerate(head_lines):
        d.text((MARGIN, ly + 22 + i * 46), line, font=F_LEAD, fill=NAVY)
    dek = ("Trump targets 'excess factory capacity'. China faces the highest "
           "rates — and the duties won't stack on July's tariffs.")
    dek_lines = wrap(d, dek, F_DEK, 616)
    assert len(dek_lines) <= 2, f"dek wraps to {len(dek_lines)} lines"
    dy = ly + 22 + 2 * 46 + 8
    for i, line in enumerate(dek_lines):
        d.text((MARGIN, dy + i * 21), line, font=F_DEK, fill=INK)
    d.text((MARGIN, dy + len(dek_lines) * 21 + 6),
           "WASHINGTON — Proposed Wednesday, reported Thursday 26 November 2026.",
           font=F_DATELINE, fill=GRAY)

    # lead stat panel: big "14" on the left, label + facts on the right.
    # ("14" at 72pt is ~80 px wide, so the right column starts clear of it.)
    px, py, pw, ph = 668, 104, 322, 172
    d.rectangle([px, py, px + pw, py + ph], fill=PANEL, outline=LINE, width=1)
    d.text((px + 12, py + 44), "14", font=F_BIG, fill=RED)
    fx = px + 118
    d.text((fx, py + 40), "TRADING PARTNERS", font=F_PANEL_H, fill=NAVY)
    d.text((fx, py + 58), "NAMED", font=F_PANEL_H, fill=NAVY)
    d.line([fx, py + 80, px + pw - 14, py + 80], fill=LINE, width=1)
    for i, fact in enumerate(["CHINA — highest rates",
                              "JAPAN + EU — also named",
                              "ASIA STOCKS — rebound"]):
        d.text((fx, py + 90 + i * 18), fact, font=F_PANEL_B, fill=INK)

    # --- section header ------------------------------------------------
    sy = 296
    d.text((MARGIN, sy), "THE BRIEFING — BY REGION", font=F_SEC, fill=NAVY)
    d.line([MARGIN, sy + 24, W - MARGIN, sy + 24], fill=NAVY, width=2)

    # --- band 1: middle east + europe ----------------------------------
    y = draw_band(d, 328,
                  (ME, "MIDDLE EAST — 4 STORIES", MIDDLE_EAST),
                  (EU, "EUROPE — 4 STORIES", EUROPE))
    # --- band 2: asia + americas & sport -------------------------------
    y = draw_band(d, y + 8,
                  (ASIA_C, "ASIA — 4 STORIES", ASIA),
                  (AMER, "NORTH AMERICA + SPORT — 4 STORIES", AMERICAS))

    # --- also in brief --------------------------------------------------
    ay = y + 6
    d.text((MARGIN, ay), "ALSO IN BRIEF", font=F_SEC, fill=ALSO)
    d.line([MARGIN, ay + 24, W - MARGIN, ay + 24], fill=ALSO, width=2)
    col_w = (CONTENT_W - 36) // 2
    ry = ay + 32
    for i, line in enumerate(ALSO_LEFT):
        d.text((MARGIN, ry + i * 13), "•  " + line, font=F_ALSO, fill=INK)
    for i, line in enumerate(ALSO_RIGHT):
        d.text((MARGIN + col_w + 36, ry + i * 13), "•  " + line,
               font=F_ALSO, fill=INK)
    ay_end = ry + 5 * 13

    # --- market ticker --------------------------------------------------
    ty = ay_end + 10
    d.rectangle([0, ty, W, ty + 36], fill=NAVY)
    d.text((W // 2, ty + 4), TICKER_L1, font=F_TICK, fill=WHITE, anchor="ma")
    d.text((W // 2, ty + 19), TICKER_L2, font=F_TICK, fill=(180, 196, 220),
           anchor="ma")

    # --- footer ---------------------------------------------------------
    fy = ty + 40
    d.text((MARGIN, fy),
           "All events Thursday 26 November 2026  •  Compiled from Reuters, AP, "
           "BBC  •  make.fun news-image-20261126 — V3 briefing",
           font=F_FOOT, fill=GRAY)
    assert fy + 14 <= H, f"layout overflows: footer ends {fy + 14}"

    out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    img.save(out_path, "PNG")
    data = open(out_path, "rb").read()
    assert len(data) <= 1048576, f"entry.png too big: {len(data)} bytes"
    assert img.size == (1024, 1024)
    print(f"wrote {out_path} ({len(data)} bytes, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")


if __name__ == "__main__":
    main()
