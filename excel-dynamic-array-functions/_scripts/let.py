import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 680, "LET names the revenue calculation once and reuses it twice, as the third column and as the sort key, instead of writing and calculating it twice")
s.header("Fundamentals", "Excel dynamic array functions", "LET", 0,
         "Name an intermediate result once inside a formula, then reuse it as often as you like.")
s.chip(60, 156, "LET( name1, value1, [name2, value2, ...], calculation )")
s.returns("TABLE or SCALAR VALUE", 153)
CW = 7.15  # Consolas 13px
def mono(x, y, txt, col=NAVY, size=13, weight="400"):
    s.add(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" font-weight="{weight}" fill="{col}" xml:space="preserve">{txt}</text>')
def mark(x, y, col_from, n, fill, stroke=None):
    s.rect(x+col_from*CW-2, y-14, n*CW+4, 19, fill, stroke, 3)
# ---------- left: without LET ----------
LX, LY, LW = 60, 204, 500
s.rect(LX, LY, LW, 400, CARD, LIGHT)
s.t(LX+20, LY+30, "Without LET", 16, weight="700"); s.t(LX+130, LY+30, "the revenue expression twice", 13, GREY)
lines = ["= SORTBY(",
         "    HSTACK( tblTargets[Salesperson], tblTargets[Target],",
         "      MAP( tblTargets[Salesperson], LAMBDA( n, … ) ) ),",
         "    MAP( tblTargets[Salesperson], LAMBDA( n, … ) ),",
         "    -1 )"]
y0 = LY+66
for i, l in enumerate(lines):
    y = y0 + i*24
    if i == 2: mark(LX+20, y, 6, 46, HL)
    if i == 3: mark(LX+20, y, 4, 46, HL)
    mono(LX+20, y, l.replace("&", "&amp;"))
s.t(LX+20, y0+5*24+4, "… = SUMPRODUCT( ( tblSales[Salesperson] = n ) * tblSales[Revenue] )", 10.5, GREY, font=MONO)
s.add(f'<circle cx="{LX+36}" cy="{y0+5*24+34}" r="10" fill="{RED}"/>'); s.t(LX+36, y0+5*24+39, "2×", 11, "#FFFFFF", "middle", "700")
s.t(LX+54, y0+5*24+39, "written twice, calculated twice, and both copies must be kept equal", 12, RED, weight="700")
# result
ry = LY+262
data = [("Els", "15,000", "10,010"), ("Carla", "9,500", "8,460"), ("Anke", "12,000", "7,725"), ("Femke", "10,000", "7,180"), ("Dirk", "7,000", "6,360"), ("Bram", "8,000", "5,675")]
ws = [140, 110, 110]
x = LX+20
for j, h in enumerate(["Salesperson", "Target", "Revenue"]):
    s.rect(x, ry, ws[j], 18, NAVY); s.t(x+8, ry+13, h, 11, "#FFFFFF", weight="700"); x += ws[j]
for r, row in enumerate(data):
    x = LX+20
    for j, v in enumerate(row):
        s.rect(x, ry+18+r*18, ws[j], 18, ["#E1ECF6", "#F1F1F1", "#E3F1E8"][j], LIGHT)
        s.t(x+(8 if j == 0 else ws[j]-8), ry+31+r*18, v, 11, NAVY, "start" if j == 0 else "end", "700" if j == 2 else "400")
        x += ws[j]
s.rect(LX+20, ry+18, sum(ws), 108, "none", SPILL, 0, 1.6)
# the three LET parts above the result columns
x = LX+20
for j, (lab, col) in enumerate([("names", SPILL), ("tblTargets[Target]", GREY), ("rev", GREEN)]):
    w = len(lab)*6.6+16; cxm = x + ws[j]/2
    s.rect(cxm-w/2, ry-22, w, 18, col, None, 9)
    s.t(cxm, ry-9, lab, 11, "#FFFFFF", "middle", "700", font=MONO)
    x += ws[j]
s.t(LX+390, ry+34, "Result: the same", 11, NAVY, weight="700"); s.t(LX+390, ry+50, "either way,", 11, NAVY, weight="700")
s.t(LX+390, ry+70, "sorted by rev,", 11, GREY); s.t(LX+390, ry+86, "highest first", 11, GREY)
# ---------- right: with LET ----------
RX, RW = 580, 560
s.rect(RX, LY, RW, 400, CARD, LIGHT)
s.t(RX+20, LY+30, "With LET", 16, weight="700"); s.t(RX+108, LY+30, "name it once, reuse it", 13, GREY)
def pill(x, y, name, col):
    w = len(name)*CW+20
    s.rect(x, y-16, w, 24, col, None, 12)
    s.t(x+w/2, y+1, name, 13, "#FFFFFF", "middle", "700", font=MONO)
    return w
px = RX+24
s.t(px, LY+62, "1", 12, ORANGE, weight="700"); pill(px+16, LY+68, "names", SPILL)
mono(px+100, LY+72, "= tblTargets[Salesperson]")
s.t(px, LY+112, "2", 12, ORANGE, weight="700"); pill(px+16, LY+118, "rev", GREEN)
mono(px+100, LY+122, "= MAP( names, LAMBDA( n, SUMPRODUCT(")
mono(px+100, LY+144, "    ( tblSales[Salesperson] = n ) * tblSales[Revenue] ) ) )")
s.rect(px+100, LY+156, 132, 22, "#E3F1E8", None, 11); s.t(px+166, LY+171, "calculated once", 12, GREEN, "middle", "700")
s.t(px, LY+256, "3", 12, ORANGE, weight="700"); s.t(px+16, LY+256, "calculation, the last argument = the result", 12, GREY)
cy = LY+300
calc = "SORTBY( HSTACK( names, tblTargets[Target], rev ), rev, -1 )"
cx0 = px+16
s.rect(cx0-10, cy-28, len(calc)*CW+20, 44, "#FAFAFA", LIGHT, 4)
i1 = calc.index("rev"); i2 = calc.index("rev", i1+1); i0 = calc.index("names")
mark(cx0, cy, i1, 3, "#E3F1E8", GREEN); mark(cx0, cy, i2, 3, "#E3F1E8", GREEN); mark(cx0, cy, i0, 5, "#E1ECF6", SPILL); it = calc.index("tblTargets[Target]"); mark(cx0, cy, it, 18, "#F1F1F1", GREY)
mono(cx0, cy, calc)
# arrows from rev pill to both uses
sx, sy = px+16+(3*CW+20)/2, LY+130
for k, (i, lab) in enumerate(((i1, "3rd column"), (i2, "sort key"))):
    tx = cx0 + i*CW + 1.5*CW
    s.add(f'<path d="M{sx} {sy} C {sx} {cy-40-k*16}, {tx} {cy-70-k*16}, {tx} {cy-20}" fill="none" stroke="{GREEN}" stroke-width="1.6" marker-end="url(#ah)"/>')
    s.t(tx + (10 if k == 0 else -10), cy+34, lab, 11, GREEN, "end" if k == 0 else "start", "700")
s.t(RX+24, LY+372, "Each name can use the names before it. The names exist only inside this formula.", 12, GREY)
s.t(60, 650, "Calculate once, reuse twice: shorter, faster and easier to read.", 18, weight="700")
s.save(sys.argv[1])
