import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"; PINK = "#C55A9E"
s = Svg(1200, 680, "Aggregation after iteration: the CSE formula {= SUM( col_1 * col_2 )} multiplies row by row into a temporary in-memory array, then SUM aggregates it into one scalar value")
s.header("Fundamentals", "Excel dynamic array functions", "Aggregation after iteration", 0,
         "How a CSE formula is evaluated: iterate first, set the results aside in memory, then aggregate.")
def cell(x, y, w, h, txt="", fill=CARD, color=NAVY, size=15, weight="400", stroke="#B9BABA"):
    s.rect(x, y, w, h, fill, stroke, 0, 0.8)
    if txt != "": s.t(x+w/2, y+h/2+5.5, txt, size, color, "middle", weight)
def arrow(x1, y1, x2, y2, col=GREY, dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    s.add(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="1.6"{d} marker-end="url(#ah)"/>')
def badge(cx, cy, n): s.num(cx, cy, n, 11)
def calc(x, yc, n):
    s.rect(x, yc-10, 48, 20, CARD, NAVY, 10, 1.2)
    s.t(x+24, yc+4, f"calc {n}", 11, NAVY, "middle", "700")
# ---------- formula ----------
FY = 166
s.rect(60, FY, 1080, 62, CARD, LIGHT)
fx = 330; fy = FY+40
parts = [("{= ", ORANGE, "700"), ("SUM( ", NAVY, "700"), ("col_1 * col_2", SPILL, "700"), (" )", NAVY, "700"), (" }", ORANGE, "700")]
CW = 13.2
x = fx; pos = {}
for txt, col, wt in parts:
    pos[txt] = (x, x+len(txt)*CW)
    s.t(x, fy, txt, 24, col, weight=wt, font=MONO); x += len(txt)*CW
a, b = pos["col_1 * col_2"]
s.rect(a-6, FY+12, b-a+12, 38, "none", SPILL, 4, 1.6)
badge(a-6, FY+12, 1)
sa, sb = pos["SUM( "]
badge(sa+4, FY+12, 4)
s.t(84, FY+30, "curly braces:", 12, GREY)
s.t(84, FY+46, "entered with Ctrl+Shift+Enter", 12, NAVY, weight="700")
RED = "#C0392B"
nx = b+110
s.add(f'<path d="M{nx-14} {FY+12} V{FY+50}" stroke="{LIGHT}" stroke-width="1"/>')
s.t(nx, FY+22, "Originally, pressed with Enter only:", 12, GREY)
s.t(nx, FY+39, "200, the result of the first iteration", 12, RED, weight="700")
s.t(nx, FY+55, "one output cell asked, and Enter means aggregation only", 11, GREY)
# ---------- flow ----------
Y = 244
s.rect(60, Y, 1080, 228, CARD, LIGHT)
gx, gy, rh = 150, Y+80, 34
def tag(x, y, txt, w=70):
    s.add(f'<path d="M{x} {y+10} L{x+10} {y} H{x+w} V{y+20} H{x+10} Z" fill="#E1ECF6" stroke="{SPILL}" stroke-width="1.5" stroke-linejoin="round"/>')
    s.add(f'<circle cx="{x+9}" cy="{y+10}" r="2.2" fill="{CARD}" stroke="{SPILL}" stroke-width="1.1"/>')
    s.t(x+10+(w-10)/2, y+14.5, txt, 12, SPILL, "middle", "700", font=MONO)
tag(gx+5, gy-43, "col_1"); tag(gx+85, gy-43, "col_2")
cell(gx, gy-18, 80, 18, "A", "#EDEDED", GREY, 11)
cell(gx+80, gy-18, 80, 18, "B", "#EDEDED", GREY, 11)
for r in range(3): cell(gx-22, gy+r*rh, 22, rh, str(r+1), "#EDEDED", GREY, 11)
for r in range(3):
    cell(gx, gy+r*rh, 80, rh, "10", BLUE if r == 0 else CARD)
    cell(gx+80, gy+r*rh, 80, rh, "20", BLUE if r == 0 else CARD)
s.rect(gx, gy, 80, 3*rh, "none", SPILL, 0, 1.6); s.rect(gx+80, gy, 80, 3*rh, "none", SPILL, 0, 1.6)
s.t(gx+80, Y+28, "input: Defined Names", 14, SPILL, "middle", "700")
# iteration arrows
for r in range(2):
    y1, y2 = gy+r*rh+rh/2, gy+(r+1)*rh+rh/2
    s.add(f'<path d="M{gx-28} {y1} C{gx-48} {y1+6} {gx-48} {y2-6} {gx-28} {y2}" fill="none" stroke="{PINK}" stroke-width="1.6" marker-end="url(#ah)"/>')
badge(gx-58, gy+rh*1.5, 2)
s.t(gx+80, gy+3*rh+28, "iterate row by row", 12, PINK, "middle", "700")
# row context
rx = 336
s.t(rx+118, Y+28, "row context", 14, NAVY, "middle", "700")
s.t(rx+118, Y+46, "the formula becomes A1 × B1, A2 × B2, A3 × B3", 11, GREY, "middle")
for r in range(3):
    y = gy+r*rh+rh/2
    arrow(gx+166, y, rx-4, y, PINK if r == 0 else LIGHT)
    calc(rx+4, y, r+1)
    s.t(rx+118, y-1, f"A{r+1} × B{r+1}", 14, NAVY, "middle", "700")
    s.t(rx+118, y+14, "10 × 20 = 200", 11, GREY, "middle")
# temporary array
tx = 620
for r in range(3):
    y = gy+r*rh+rh/2
    arrow(rx+196, y, tx-6, y, ORANGE)
    cell(tx, gy+r*rh, 90, rh, "200", HL, "#B5601F", 15, "700")
s.add(f'<rect x="{tx-6}" y="{gy-6}" width="102" height="{3*rh+12}" fill="none" stroke="{ORANGE}" stroke-width="1.6" stroke-dasharray="5 3" rx="4"/>')
s.t(tx+45, Y+28, "temporary array", 14, "#B5601F", "middle", "700")
s.t(tx+45, Y+46, "in memory, never shown", 11, GREY, "middle")
badge(tx+110, gy-2, 3)
# aggregate
ax = 790
arrow(tx+102, gy+rh*1.5, ax-6, gy+rh*1.5, GREY)
s.rect(ax-6, gy+rh*1.5-28, 172, 56, "#F6F6F6", None, 4)
s.t(ax+80, gy+rh*1.5-6, "SUM( {200; 200; 200} )", 12.5, NAVY, "middle", "700", font=MONO)
s.t(ax+80, gy+rh*1.5+14, "aggregate afterwards", 11, GREY, "middle")
badge(ax+8, gy+rh*1.5-28, 4)
s.t(ax+80, Y+28, "aggregation", 14, NAVY, "middle", "700")
calc(ax+56, gy+rh*1.5+42, 4)
# output
ox = 1010
arrow(ax+166, gy+rh*1.5, ox-6, gy+rh*1.5, GREEN)
cell(ox, gy+rh*1.5-24, 100, 48, "600", "#E3F1E8", GREEN, 22, "700", GREEN)
s.rect(ox, gy+rh*1.5-24, 100, 48, "none", GREEN, 0, 2)
s.t(ox+50, Y+28, "output", 14, GREEN, "middle", "700")
s.t(ox+50, gy+rh*1.5+46, "one scalar value", 11, GREY, "middle")
badge(ox+100, gy+rh*1.5-24, 5)
# ---------- steps ----------
SY = 490
s.rect(60, SY, 1080, 106, CARD, LIGHT)
steps = [("× has priority", "the product is", "evaluated first"),
         ("Iterate", "over the input,", "row by row"),
         ("Set aside", "each product in a", "temporary array in memory"),
         ("Aggregate", "SUM folds the", "temporary array"),
         ("Output", "one scalar value,", "shown once")]
for i, (t1, l1, l2) in enumerate(steps):
    x = 84 + i*212
    badge(x+12, SY+32, i+1)
    s.t(x+32, SY+37, t1, 15, NAVY, weight="700")
    s.t(x+32, SY+62, l1, 12, GREY)
    s.t(x+32, SY+80, l2, 12, GREY)
s.rect(ax-12, Y+188, 342, 26, HL, None, 4)
s.t(ax+159, Y+206, "4 calculations: 3 during iteration + 1 aggregation", 13, NAVY, "middle", "700")
s.t(60, 650, "A CSE formula iterates first and aggregates afterwards: 4 calculations for one result.", 18, weight="700")
s.save(sys.argv[1])
