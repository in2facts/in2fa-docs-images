import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; XG = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 720, "FILTER keeps the rows where the include array is TRUE")
s.header("Fundamentals", "Excel dynamic array functions", "FILTER: keep the rows that match", 0,
         "FILTER tests every row against a condition and spills only the rows where the test is TRUE.")
cols = [("Date", 92, "start"), ("Salesperson", 84, "start"), ("Region", 62, "start"), ("Product", 74, "start"), ("Revenue", 70, "end")]
TW = sum(w for _, w, _ in cols)
rows = [("05-Jan-2026", "Anke", "North", "Laptop", "2,850"), ("06-Jan-2026", "Bram", "South", "Monitor", "1,100"),
        ("08-Jan-2026", "Carla", "East", "Mouse", "500"), ("12-Jan-2026", "Els", "North", "Laptop", "1,900"),
        ("19-Jan-2026", "Carla", "North", "Monitor", "1,760"), ("23-Jan-2026", "Femke", "West", "Laptop", "3,800"),
        ("26-Jan-2026", "Anke", "North", "Webcam", "900"), ("06-Feb-2026", "Anke", "East", "Laptop", "4,750")]
keep = [r[2] == "North" for r in rows]
HY, RH = 238, 26
def header(x):
    s.rect(x, HY, TW, RH, NAVY); cx = x
    for n, w, a in cols:
        s.t(cx+8 if a == "start" else cx+w-8, HY+18, n, 13, "#FFFFFF", a, "700"); cx += w
def row(x, y, r, style):
    cx = x
    for (n, w, a), v in zip(cols, r):
        if n == "Region" and style == "keep": s.rect(cx, y, w, RH, HL)
        s.t(cx+8 if a == "start" else cx+w-8, y+18, v, 13, FADE if style == "drop" else NAVY, a, "700" if style == "keep" else "400")
        cx += w
    s.add(f'<line x1="{x}" y1="{y+RH}" x2="{x+TW}" y2="{y+RH}" stroke="{LIGHT}"/>')

SX = 60
s.chip(SX, 182, '= FILTER( tblSales, tblSales[Region] = "North" )')
s.t(SX, HY-10, "tblSales", 13, GREY, weight="700", font=MONO)
header(SX)
for i, r in enumerate(rows):
    y = HY+RH+i*RH
    s.rect(SX, y, TW, RH, CARD)
    row(SX, y, r, "keep" if keep[i] else "drop")
s.rect(SX, HY, TW, RH*9, "none", LIGHT)
# include column
IX, IW = SX+TW+12, 78
s.t(IX, HY-10, "include", 13, ORANGE, weight="700")
s.rect(IX, HY, IW, RH, ORANGE); s.t(IX+IW/2, HY+18, "= \"North\"", 12, NAVY, "middle", "700", font=MONO)
for i, k in enumerate(keep):
    y = HY+RH+i*RH
    s.rect(IX, y, IW, RH, HL if k else CARD, LIGHT)
    s.t(IX+IW/2, y+18, "TRUE" if k else "FALSE", 12, XG if k else FADE, "middle", "700" if k else "400", font=MONO)
# arrow and result
AX = IX+IW+14
s.add(f'<line x1="{AX}" y1="{HY+RH*4.5}" x2="{AX+40}" y2="{HY+RH*4.5}" stroke="{GREY}" stroke-width="2" marker-end="url(#ah)"/>')
RX = AX+54
s.t(RX, HY-10, "spilled result: 4 of 8 rows", 13, GREY, weight="700")
header(RX)
kept = [r for r, k in zip(rows, keep) if k]
for i, r in enumerate(kept):
    y = HY+RH+i*RH
    s.rect(RX, y, TW, RH, CARD); row(RX, y, r, "plain")
s.rect(RX, HY, TW, RH*(len(kept)+1), "none", SPILL, 0, 1.6)

# logic cards
cards = [("AND with ×", "both conditions must be TRUE",
          [("TRUE × TRUE", "1", True), ("TRUE × FALSE", "0", False), ("FALSE × TRUE", "0", False)]),
         ("OR with +", "at least one condition is TRUE",
          [("TRUE + FALSE", "1", True), ("FALSE + TRUE", "1", True), ("FALSE + FALSE", "0", False)]),
         ("No match?", "add if_empty, or Excel returns #CALC!", None)]
for i, (t, sub, lines) in enumerate(cards):
    x = 60 + i*367
    s.rect(x, 500, 346, 160, CARD, LIGHT)
    if False:
        s.add(f'<text x="{x+20}" y="530" font-size="18" font-weight="700" fill="{NAVY}">{t[:-1]}<tspan font-family="{MONO}">{t[-1]}</tspan></text>')
    else:
        s.t(x+20, 530, t, 18, weight="700")
    s.t(x+20, 550, sub, 13, GREY)
    if lines:
        for j, (expr, val, k) in enumerate(lines):
            y = 582 + j*26
            s.t(x+20, y, expr, 13, font=MONO)
            s.t(x+168, y, "= " + val, 13, font=MONO, weight="700")
            s.t(x+220, y, "keep" if k else "drop", 13, XG if k else FADE, weight="700")
    else:
        s.t(x+20, 584, '= FILTER( tblSales,', 13, font=MONO)
        s.t(x+20, 604, '    tblSales[Region] = "Central",', 13, font=MONO)
        s.t(x+20, 624, '    "No sales" )', 13, font=MONO)
        s.t(x+232, 624, "→ No sales", 13, weight="700")
s.add(f'<text x="60" y="700" font-size="18" font-weight="700" fill="{NAVY}">Use × and <tspan font-family="{MONO}">+</tspan>, not <tspan font-family="{MONO}">AND( )</tspan> or <tspan font-family="{MONO}">OR( )</tspan>: those collapse the whole array into one TRUE or FALSE.</text>')
s.returns("TABLE")
s.save(sys.argv[1])
