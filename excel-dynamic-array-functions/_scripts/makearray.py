import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; BT = "#EAF1F8"
s = Svg(1200, 680, "MAKEARRAY builds a 5 by 5 multiplication table: every cell is r times c, from its own position")
s.header("Text processing &amp; iteration", "Excel dynamic array functions", "MAKEARRAY: build an array from its positions", 0,
         "MAKEARRAY creates rows × cols cells and fills each one from its own row and column number.")
s.chip(60, 160, "= MAKEARRAY( 5, 5, LAMBDA( r, c, r * c ) )")
GX, GY, CW, CH = 130, 262, 64, 42
R0, C0 = 3, 5
s.t(GX-26, GY-30, "r ↓  c →", 12, GREY, "middle", "700")
for c in range(1, 6):
    s.add(f'<circle cx="{GX+(c-0.5)*CW}" cy="{GY-18}" r="11" fill="{SPILL}"/>'); s.t(GX+(c-0.5)*CW, GY-14, str(c), 12, "#FFFFFF", "middle", "700")
for r in range(1, 6):
    s.add(f'<circle cx="{GX-22}" cy="{GY+(r-0.5)*CH}" r="11" fill="{ORANGE}"/>'); s.t(GX-22, GY+(r-0.5)*CH+4, str(r), 12, "#FFFFFF", "middle", "700")
    for c in range(1, 6):
        x, y = GX+(c-1)*CW, GY+(r-1)*CH
        hit = (r, c) == (R0, C0)
        f = HL if hit else (BT if r == R0 or c == C0 else CARD)
        s.rect(x, y, CW, CH, f, LIGHT)
        s.t(x+CW/2, y+CH/2+5, str(r*c), 15 if hit else 14, ORANGE if hit else NAVY, "middle", "700" if hit else "400")
s.rect(GX+(C0-1)*CW, GY+(R0-1)*CH, CW, CH, "none", ORANGE, 0, 2.4)
s.rect(GX, GY, 5*CW, 5*CH, "none", SPILL, 0, 1.6)
s.t(GX, GY+5*CH+22, "5 rows × 5 columns = 25 cells, one rule", 12, GREY)
# lambda box
LX, LY, LW, LH = 540, 262, 330, 210
cx, cy = GX+C0*CW, GY+(R0-0.5)*CH
s.add(f'<path d="M{cx+4} {cy} C {cx+60} {cy}, {LX-60} {LY+105}, {LX-6} {LY+105}" fill="none" stroke="{ORANGE}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.rect(LX, LY, LW, LH, CARD, ORANGE, 6, 1.6)
s.t(LX+20, LY+30, "LAMBDA( r, c, r * c )", 13, NAVY, weight="700", font=MONO)
s.t(LX+20, LY+52, "runs once per position: 25 times", 12, GREY)
s.t(LX+20, LY+96, "r =", 14, GREY, font=MONO); s.add(f'<circle cx="{LX+68}" cy="{LY+91}" r="11" fill="{ORANGE}"/>'); s.t(LX+68, LY+96, "3", 12, "#FFFFFF", "middle", "700")
s.t(LX+20, LY+132, "c =", 14, GREY, font=MONO); s.add(f'<circle cx="{LX+68}" cy="{LY+127}" r="11" fill="{SPILL}"/>'); s.t(LX+68, LY+132, "5", 12, "#FFFFFF", "middle", "700")
s.t(LX+120, LY+116, "3 × 5 = 15", 26, ORANGE, weight="700")
s.t(LX+20, LY+182, "row 3, column 5 of the new array", 12, GREY)
# card
NX = 910
s.rect(NX, LY, 230, LH, CARD, LIGHT)
s.t(NX+20, LY+32, "No source range", 15, weight="700")
for k, l in enumerate(["Nothing is read from the sheet:", "each value comes only from", "its own row and column number.", "", "rows and cols can be formulas", "too, e.g. COUNTA( … ), so the", "array resizes itself."]):
    s.t(NX+20, LY+60+k*20, l, 13, GREY)
# strip
SY = 516
s.rect(60, SY, 1080, 104, CARD, LIGHT)
s.t(84, SY+30, "Same tool, other rule: labels from the position", 15, weight="700")
s.t(84, SY+54, 'MAKEARRAY( 2, 3, LAMBDA( r, c, "R" &amp; r &amp; "C" &amp; c ) )', 12, NAVY, font=MONO)
for r in range(2):
    for c in range(3):
        x, y = 560+c*76, SY+28+r*28
        s.rect(x, y, 76, 28, CARD, LIGHT); s.t(x+38, y+19, f"R{r+1}C{c+1}", 13, NAVY, "middle")
s.rect(560, SY+28, 228, 56, "none", SPILL, 0, 1.4)
s.t(820, SY+54, "a grid of coordinates, a calendar,", 13, GREY)
s.t(820, SY+74, "a lookup matrix…", 13, GREY)
s.t(60, 656, "MAKEARRAY needs only a size and a rule: the position is the input.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
