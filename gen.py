#!/usr/bin/env python3
"""Slate/coral daily brief, Fri 4 Dec 2026: 41 stories, checker cards,
masthead top-right, ALSO ticker right, hero bottom-left, pin map bottom-middle."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
SLATE = (30, 42, 50); SLATE2 = (47, 62, 70); CORAL = (255, 107, 87)
PAPER = (244, 238, 225); WHITE = (255, 252, 245); INK = (24, 32, 38)
MUT = (168, 182, 188); GOLD = (242, 193, 78)
FD = "/usr/share/fonts/truetype/noto/"
def F(name, size): return ImageFont.truetype(FD + name, size)
CB = lambda s: F("NotoSans-CondensedBold.ttf", s)
CR = lambda s: F("NotoSans-Condensed.ttf", s)
XB = lambda s: F("NotoSans-CondensedExtraBold.ttf", s)

img = Image.new("RGB", (W, H), SLATE)
d = ImageDraw.Draw(img)

def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, text, font, width, fill, lh=None, maxlines=99):
    lh = lh or int(font.size * 1.12)
    for i, ln in enumerate(wrap(d, text, font, width)[:maxlines]):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + min(len(wrap(d, text, font, width)), maxlines) * lh

# ---- DATE CHECK strip (top) ----
d.rectangle([0, 0, W, 48], fill=CORAL)
d.rectangle([0, 0, 150, 48], fill=SLATE)
d.text((12, 12), "DATE CHECK", font=XB(24), fill=WHITE)
block(162, 5, "FRI 4 DEC 2026 ONLY - 3 DEC ITEMS QUARANTINED, NOT TODAY: Gonzalez return, "
              "Kyiv mall strike, Nepal 3,915, WMO El Nino, 1-tanker Hormuz claim, Houthi debris injuries",
      CB(15), 850, WHITE, lh=19)

# ---- coral lead block top-left ----
d.rectangle([12, 56, 548, 144], fill=CORAL)
d.text((24, 62), "PAPUA TOLL 64  -  SAROV 5 DEAD", font=XB(31), fill=WHITE)
d.text((24, 98), "HORMUZ CLAIM UNVERIFIED - PAYROLLS -6,000", font=XB(23), fill=SLATE)
d.text((24, 126), "13 lead stories + 28 also = 41, each with sources + status", font=CB(16), fill=SLATE)

# ---- masthead slate top-right ----
d.rectangle([556, 56, 1012, 144], fill=SLATE)
d.text((572, 60), "THE 41 DAILY", font=XB(44), fill=WHITE)
d.rectangle([572, 108, 640, 114], fill=CORAL)
d.text((650, 102), "FRIDAY 4 DECEMBER 2026", font=XB(21), fill=GOLD)
d.text((572, 124), "SLATE / CORAL EDITION - BREADTH CONTROL", font=CB(15), fill=MUT)

MAIN = [
 ("2", "RUSSIA - SAROV", "5 workers dead at nuclear-weapons research centre; Thu night 3 Dec, disclosed Fri. Gunpowder charge self-detonated in conventional ammo unit; fire out, radiation normal, no threat.", "Reuters / AP - OFFICIAL"),
 ("3", "UKRAINE - STRIKES", "Kyiv says it struck Sverdlov explosives plant, Dzerzhinsk (Nizhny Novgorod) overnight into Fri; 53rd GRAU Arsenal also targeted; governor: 2 industrial sites damaged by drones.", "Reuters / Ukraine Gen. Staff - REPORTED"),
 ("4", "GAZA - WINTER AID", "Winter Emergency Committee Fri: displacement sites are 'disaster zones', urges move to higher ground. 22,500 flooded/damaged tents announced Thu; 5-year-old drowned in Khan Younis Wed.", "Anadolu / ANTARA - REPORTED"),
 ("5", "IRAN - HORMUZ CLAIM", "IRGC claims 3 tankers hit mines overnight and burned: 2 north of Khasab, 1 near Musandam. No names or casualties given; NOT independently verified.", "AP / Arab News - CLAIM"),
 ("6", "RUSSIA - UK/FRANCE ROW", "Burnham-Macron transcript row grows Fri: UK envoy Nigel Casey at Russian MFA calls it fake; France summons senior Russian official in Paris. Summons announced Thu; alleged call 16 Oct.", "Reuters / AP - CONFIRMED"),
 ("7", "UNITED STATES - JOBS", "Nov payrolls -6,000 vs Reuters forecast +90,000; jobless rate 4.1% to 4.0% as labour force shrank. October payrolls revised to +144,000.", "Reuters / BLS - OFFICIAL"),
 ("8", "INDIA - RBI RATES", "Repo rate +50bp Fri, 5.50% to 6.00%, MPC vote 5-1; Oct retail inflation 6.09%, above 6% tolerance cap; stance stays 'calibrated tightening'.", "RBI / Reuters - OFFICIAL"),
 ("9", "MARKETS - BITCOIN", "Fri tested $50,000, around $51,100, lowest since Aug 2024 (CoinDesk); US spot Bitcoin ETFs lost $715.6m Thu. Friday snapshot, not the close.", "CoinDesk / Reuters - TODAY"),
 ("10", "TECH - OPENAI", "WSJ Fri: annualised revenue to end-Nov about $50bn, flat about 2 months, nearly 20% below Q4 internal target; AI/chip shares pressured, Nvidia down about 4% early.", "WSJ / Investopedia - REPORTED"),
 ("11", "SOUTH KOREA - COURTS", "Seoul appeals court Fri cuts Yoon Suk Yeol 30 to 23 years (drone to North Korea, 2024 martial-law pretext); Kim Yong-hyun 23 years, Yeo In-hyung 10 years.", "Reuters / Yonhap - CONFIRMED"),
 ("12", "NORTH KOREA - SUB", "South Korean military intel disclosed Fri: exterior of first nuclear-powered sub, said 8,700 tonnes, in final construction stage; working reactor and operation timing unclear.", "Reuters / Yonhap - REPORTED"),
 ("13", "SAUDI ARABIA - HOUTHI", "Air defence intercepted Houthi cruise missile toward Riyadh region Fri, second straight night. Debris that injured 4 people was Thu, not Fri.", "Al Jazeera / Gulf News-SPA - REPORTED"),
]

# ---- checker cards 2-13 (3 cols x 4 rows) ----
gx, gy, cw, ch, gap = 12, 150, 232, 132, 8
for i, (num, title, body, src) in enumerate(MAIN):
    x = gx + (i % 3) * (cw + gap); y = gy + (i // 3) * (ch + gap)
    dark = (i + i // 3) % 2 == 1
    d.rectangle([x, y, x + cw, y + ch], fill=SLATE2 if dark else WHITE,
                outline=SLATE, width=2)
    d.rectangle([x, y, x + 34, y + 30], fill=CORAL)
    d.text((x + 17, y + 4), num, font=XB(20), fill=WHITE, anchor="ma")
    d.text((x + 40, y + 5), title, font=XB(17), fill=GOLD if dark else SLATE)
    block(x + 8, y + 33, body, CR(13.5), cw - 16, WHITE if dark else INK, lh=15, maxlines=5)
    d.text((x + 8, y + ch - 20), src, font=CB(12.5), fill=MUT if dark else (176, 62, 44))

# ---- hero scene bottom-left: story 1 Papua ----
hx, hy, hw, hh = 12, 710, 356, 302
d.rectangle([hx, hy, hx + hw, hy + hh], fill=SLATE)
d.ellipse([hx + 268, hy + 18, hx + 348, hy + 98], fill=CORAL)          # sun
d.polygon([(hx, hy + 150), (hx + 110, hy + 52), (hx + 220, hy + 150)], fill=(84, 110, 96))
d.polygon([(hx + 130, hy + 150), (hx + 250, hy + 66), (hx + hw, hy + 150)], fill=(58, 84, 78))
d.rectangle([hx, hy + 148, hx + hw, hy + 158], fill=GOLD)
for j, bx in enumerate(range(hx + 18, hx + 360, 52)):                  # houses
    d.rectangle([bx, hy + 122, bx + 34, hy + 148], fill=PAPER if j % 2 else CORAL)
    d.polygon([(bx - 3, hy + 122), (bx + 17, hy + 106), (bx + 37, hy + 122)], fill=SLATE)
d.rectangle([hx, hy + 158, hx + hw, hy + hh], fill=SLATE)
d.rectangle([hx, hy + 158, hx + 44, hy + 196], fill=CORAL)
d.text((hx + 22, hy + 162), "1", font=XB(28), fill=WHITE, anchor="ma")
d.text((hx + 52, hy + 162), "INDONESIA - PAPUA", font=XB(26), fill=GOLD)
block(hx + 12, hy + 200, "Police announced Fri: 62 dead in Papua + 2 in Kendari = 64 in the series; "
      "69 injured, 11,111 displaced; Wamena 39 dead. Riots mainly 1-2 Dec - not all deaths on Fri.",
      CR(17), hw - 24, WHITE, lh=20)
d.text((hx + 12, hy + hh - 26), "Reuters / AP - OFFICIAL", font=CB(15), fill=CORAL)

# ---- pin map bottom-middle ----
mx, my, mw, mh = 376, 710, 348, 302
d.rectangle([mx, my, mx + mw, my + mh], fill=(214, 226, 224), outline=SLATE, width=3)
d.rectangle([mx, my, mx + mw, my + 34], fill=SLATE)
d.text((mx + 10, my + 5), "PIN MAP - WHERE IT HAPPENED", font=XB(19), fill=WHITE)
for (px, py, pw, ph) in [(18, 70, 90, 70), (120, 58, 130, 62), (255, 66, 84, 88),
                         (70, 168, 66, 92), (170, 150, 96, 74), (282, 196, 58, 44)]:
    d.rounded_rectangle([mx + px, my + py, mx + px + pw, my + py + ph], 26, fill=(150, 178, 168))
PINS = [(52, 100, "US JOBS"), (138, 78, "UKRAINE"), (212, 72, "SAROV"), (128, 140, "GAZA"),
        (196, 168, "HORMUZ"), (168, 118, "RIYADH"), (252, 150, "INDIA"),
        (306, 100, "SEOUL"), (306, 216, "PAPUA")]
for px, py, lab in PINS:
    cx, cy = mx + px, my + py
    d.ellipse([cx - 11, cy - 26, cx + 11, cy - 4], fill=CORAL, outline=WHITE, width=2)
    d.polygon([(cx - 8, cy - 8), (cx + 8, cy - 8), (cx, cy + 8)], fill=CORAL)
    d.ellipse([cx - 4, cy - 19, cx + 4, cy - 11], fill=WHITE)
    d.text((cx, cy + 10), lab, font=CB(12), fill=SLATE, anchor="ma")
d.text((mx + 10, my + mh - 24), "Coral pins = lead-story locations, schematic", font=CB(13), fill=SLATE)

ALSO = [
 "14 OECD lifts global growth 3.2% 2026, 3.3% 2027-28 - OECD/Reuters - FRI",
 "15 EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5y - Reuters/MLex - FRI",
 "16 Mercosur Montevideo: Milei-Lula tension, trade debate - Reuters/CNA - FRI",
 "17 Abby Choi ex-husband + 2 ex-in-laws guilty Hong Kong, life jail - AP/BBC - FRI",
 "18 Ethiopia: amended constitution effective 8 Dec; passed Thu 3 Dec - Abay/Fana - FRI",
 "19 France+UK Paris 'shadow fleet' talks, ~40 nations, sanctions - Reuters/Le Monde - FRI",
 "20 Estonia FM: close Baltic to Russia if it attacks EU/NATO - RND/DW - FRI",
 "21 Kyiv day of mourning; sometimes 700MW of 1,600MW needed - Reuters/SRN - FRI",
 "22 4 Syrian officers' bodies in Damascus; died Thu Saudi, 'training accident' - SANA/MEE - FRI",
 "23 Trump: Putin not expected Florida G20 14-15 Dec; senior official sent - AP/NYP - FRI",
 "24 Bolton sentencing Fri 09:30 EST; seek 5y+$2.25m, outcome unconfirmed - Reuters/AP - FRI",
 "25 Japan weighs defence budget ~70tn yen/$439bn vs 43tn; undecided - Reuters/TU - FRI",
 "26 France backs EU Tesla assisted-driving authorisation, vote 15 Dec - Reuters/CB - FRI",
 "27 Six EU public banks: defence funds at least 500m euros, poss. 2027 - Reuters/Euronext - FRI",
 "28 Tesla ships assisted-driving upgrade, some China models; live 2-6wk - Reuters/CNC - FRI",
 "29 Kioxia draft US listing; buyback up to 25%, 2.2tn yen - Reuters/Morningstar - FRI",
 "30 AirAsia: mandatory carbon surcharge RM2-RM15 intl from 15 Jan - Reuters/AFP - FRI",
 "31 Sensex +429.57 (+0.52%) 83,796.94; Nifty +50.40 to 25,698.90 - HBL/TB - FRI",
 "32 STOXX 600 opens -0.25% to 654.91 08:00 GMT after 6 rises - Reuters/Sharecast - FRI",
 "33 Brent ~$93, gold ~$3,735/oz Fri snapshot, US-Iran tension - Moneycontrol/HBL - FRI",
 "34 Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +.254 Hamilton +.292 - BBC/F1i - FRI",
 "35 Real Madrid extends captain Valverde to 30 June 2031 - RM/Reuters - FRI",
 "36 Andhra 204/5 beat Punjab 203/8 by 5 wkts, first SMAT final - IANS/US - FRI",
 "37 KL Rahul replaces Iyer as India ODI vice-captain vs SL 13-27 Dec - Reuters/ESPN - FRI",
 "38 Amarinder Singh quits BJP, back to Congress after 5y - HBL/Devdiscourse - FRI",
 "39 Esther Wanja Muthoni home in Kenya with baby; lashing overturned 28 Nov - People Daily - FRI",
 "40 M5.3 quake 12:47 UTC, 113km NW Lata, Solomon Is, 10km deep - USGS/ET - FRI",
 "41 Baroda beat Vidarbha 7 wkts, 167/3 chasing 162; Sun final vs Andhra - HB/TWN - FRI",
]

# ---- ALSO ticker right column ----
ax, ay, aw = 732, 150, 280
d.rectangle([ax, ay, ax + aw, 1012], fill=PAPER)
d.rectangle([ax, ay, ax + aw, ay + 36], fill=SLATE)
d.text((ax + 10, ay + 6), "ALSO FRIDAY  14-41", font=XB(21), fill=WHITE)
y = ay + 42
for item in ALSO:
    num, rest = item.split(" ", 1)
    d.text((ax + 7, y), num, font=XB(13), fill=CORAL)
    y = block(ax + 32, y, rest, CR(11.5), aw - 40, INK, lh=13, maxlines=2) + 2.5
print("also ends y=", y)
img.save("entry.png")
print("saved entry.png", img.size)
