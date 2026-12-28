import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 680, "VSTACK appends tables row by row: 8 + 7 + 6 rows become one list of 21")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "VSTACK: stack tables on top of each other", 0,
         "VSTACK appends each array below the previous one, in the order you list them.")
cols = [("Date", 92, "start"), ("Region", 62, "start"), ("Salesperson", 86, "start"), ("Revenue", 70, "end")]
TW = sum(w for _, w, _ in cols)
RH, DOT = 24, 18
regions = [("tblNorth", "North sheet", 8, NAVY, [("02-Mar-2026", "North", "Anke", "2,850"), ("26-Mar-2026", "North", "Els", "1,100")]),
           ("tblSouth", "South sheet", 7, ORANGE, [("03-Mar-2026", "South", "Bram", "880"), ("24-Mar-2026", "South", "Bram", "950")]),
           ("tblEast", "East sheet", 6, GREY, [("04-Mar-2026", "East", "Carla", "3,800"), ("21-Mar-2026", "East", "Dirk", "2,850")])]
def head(x, y):
    s.rect(x, y, TW, RH, NAVY); cx = x
    for n, w, a in cols:
        s.t(cx+8 if a == "start" else cx+w-8, y+17, n, 12, "#FFFFFF", a, "700"); cx += w
def rows(x, y, rr, color):
    """first row, dots, last row; returns bottom y"""
    out = [rr[0], None, rr[1]]
    for r in out:
        h = DOT if r is None else RH
        s.rect(x, y, TW, h, CARD)
        s.rect(x, y, 5, h, color)
        if r is None:
            s.t(x+TW/2, y+13, "⋮", 12, FADE, "middle")
        else:
            cx = x
            for (n, w, a), v in zip(cols, r):
                s.t(cx+(10 if n == "Date" else 8) if a == "start" else cx+w-8, y+17, v, 12, anchor=a); cx += w
        s.add(f'<line x1="{x}" y1="{y+h}" x2="{x+TW}" y2="{y+h}" stroke="{LIGHT}"/>')
        y += h
    return y

s.chip(60, 174, "= VSTACK( tblNorth, tblSouth, tblEast )")
# sources
SX, y = 60, 240
mids = []
for name, sheet, n, color, rr in regions:
    s.add(f'<text x="{SX}" y="{y-8}" font-size="13" fill="{NAVY}"><tspan font-family="{MONO}" font-weight="700">{name}</tspan><tspan fill="{GREY}">  {sheet} · {n} rows</tspan></text>')
    head(SX, y)
    b = rows(SX, y+RH, rr, color)
    s.rect(SX, y, TW, b-y, "none", LIGHT)
    mids.append((y+RH + b)/2)
    y = b + 40
# result
RX, ry = 480, 240
s.t(RX, ry-8, "spilled result: 8 + 7 + 6 = 21 rows", 13, GREY, weight="700")
head(RX, ry)
yy = ry+RH; secs = []
for name, sheet, n, color, rr in regions:
    top = yy
    yy = rows(RX, yy, rr, color)
    secs.append((top, yy, n, color))
s.rect(RX, ry, TW, yy-ry, "none", SPILL, 0, 1.6)
# brackets with counts and arrows from sources
for (top, bot, n, color), m in zip(secs, mids):
    bx = RX+TW+10
    s.add(f'<path d="M{bx} {top+2} h6 V{bot-2} h-6" fill="none" stroke="{color}" stroke-width="2"/>')
    s.t(bx+14, (top+bot)/2+5, f"{n} rows", 12, GREY, weight="700")
    s.add(f'<path d="M{SX+TW+6} {m} C {SX+TW+60} {m}, {RX-60} {(top+bot)/2}, {RX-8} {(top+bot)/2}" fill="none" stroke="{color}" stroke-width="1.6" marker-end="url(#ah)"/>')

# inset: different widths
IX, IY, CW, CH = 890, 214, 42, 24
s.rect(IX, IY, 250, 336, CARD, LIGHT)
s.t(IX+18, IY+30, "Different widths?", 16, weight="700")
s.t(IX+18, IY+50, "missing cells become #N/A", 13, GREY)
def blk(x, y, vals, color):
    for r, row in enumerate(vals):
        for c, v in enumerate(row):
            na = v == "#N/A"
            s.rect(x+c*CW, y+r*CH, CW, CH, HL if na else CARD, LIGHT)
            s.t(x+c*CW+CW/2, y+r*CH+16, v, 11, ORANGE if na else NAVY, "middle", "700" if na else "400")
        s.rect(x, y+r*CH, 4, CH, color)
blk(IX+18, IY+68, [["A", "B", "C"], ["A", "B", "C"]], NAVY)
blk(IX+18, IY+130, [["A", "B"], ["A", "B"]], ORANGE)
s.t(IX+18+3*CW+14, IY+90, "3 columns", 12, GREY); s.t(IX+18+3*CW+14, IY+152, "2 columns", 12, GREY)
s.t(IX+18, IY+204, "↓ VSTACK", 13, GREY, weight="700")
blk(IX+18, IY+216, [["A", "B", "C"], ["A", "B", "C"], ["A", "B", "#N/A"], ["A", "B", "#N/A"]], NAVY)
for r in (2, 3): s.rect(IX+18, IY+216+r*CH, 4, CH, ORANGE)
s.rect(IX+18, IY+216, 3*CW, 4*CH, "none", SPILL, 0, 1.4)

s.t(60, 650, "Columns stack by position, not by header: keep the same column order in every table.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
