import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; XG = "#217346"
s = Svg(1200, 600, "A spill formula: one formula, many cells")
s.header("Dynamic arrays", "Excel dynamic array functions", "One formula, many cells: spilling", 560,
         "Type the formula in one cell. Excel spills the result into as many cells as it needs.")
# source table
names = ["Anna", "Ben", "Anna", "Chris", "Ben", "Diana", "Anna"]
x0, y0 = 60, 196
s.t(x0, y0-12, "tblSales", 14, GREY, weight="700")
s.rect(x0, y0, 200, 30, NAVY); s.t(x0+14, y0+20, "Salesperson", 15, "#FFFFFF", weight="700")
for i, n in enumerate(names):
    y = y0 + 30 + i*30
    s.rect(x0, y, 200, 30, CARD if i % 2 == 0 else BG, None)
    s.t(x0+14, y+20, n, 15)
    s.add(f'<line x1="{x0}" y1="{y+30}" x2="{x0+200}" y2="{y+30}" stroke="{LIGHT}"/>')
s.rect(x0, y0, 200, 240, "none", LIGHT)
# arrow
s.add(f'<line x1="280" y1="330" x2="372" y2="330" stroke="{GREY}" stroke-width="2" marker-end="url(#ah)"/>')
s.t(326, 318, "SORT + UNIQUE", 12, GREY, "middle", "700")
# formula bar
gx = 390
s.rect(gx, 176, 470, 34, CARD, GREY)
s.add(f'<line x1="{gx+40}" y1="176" x2="{gx+40}" y2="210" stroke="{LIGHT}"/>')
s.t(gx+20, 199, "fx", 16, NAVY, "middle", font="Cambria, 'Times New Roman', serif", style="italic")
s.t(gx+52, 198, "= SORT( UNIQUE( tblSales[Salesperson] ) )", 14, font=MONO)
# grid
RH, cols, HH, ROWH, gy = 40, [("A", 110), ("B", 150), ("C", 110), ("D", 60)], 26, 30, 226
gw = RH + sum(w for _, w in cols)
s.rect(gx, gy, gw, HH + 7*ROWH, CARD, LIGHT)
s.rect(gx, gy, gw, HH, "#EFEFEF"); s.rect(gx, gy, RH, HH + 7*ROWH, "#EFEFEF")
cx = gx + RH
colx = {}
for c, w in cols:
    colx[c] = (cx, w)
    s.t(cx + w/2, gy+18, c, 13, XG if c == "B" else GREY, "middle")
    s.add(f'<line x1="{cx}" y1="{gy}" x2="{cx}" y2="{gy+HH+7*ROWH}" stroke="{LIGHT}"/>')
    cx += w
for r in range(7):
    y = gy + HH + r*ROWH
    s.t(gx+RH/2, y+20, str(8+r), 13, XG if r == 1 else GREY, "middle")
    s.add(f'<line x1="{gx}" y1="{y}" x2="{gx+gw}" y2="{y}" stroke="{LIGHT}"/>')
bx, bw = colx["B"]
res = ["Anna", "Ben", "Chris", "Diana"]
for i, n in enumerate(res):
    y = gy + HH + (1+i)*ROWH
    s.t(bx+12, y+20, n, 15)
sy = gy + HH + ROWH
s.rect(bx, sy, bw, 4*ROWH, "none", SPILL, 0, 1.6)
s.rect(bx+1, sy+1, bw-2, ROWH-2, "none", XG, 0, 2.4)
# annotations
ax = 940
def note(n, y, title, sub, tx, ty):
    s.add(f'<line x1="{ax-8}" y1="{y-5}" x2="{tx}" y2="{ty}" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="3 3"/>')
    s.add(f'<circle cx="{tx}" cy="{ty}" r="3" fill="{GREY}"/>')
    s.num(ax+12, y-5, n, 12)
    s.t(ax+32, y, title, 16, weight="700")
    s.t(ax+32, y+20, sub, 13, GREY)
note(1, 266, "Entry cell B9", "the only cell with the formula", bx+bw-6, sy+ROWH/2)
note(2, 346, "Spill range", "filled by Excel, never typed", bx+bw, sy+2.5*ROWH)
note(3, 426, "B9# refers to it all", "whatever its current size", bx+bw, sy+4*ROWH-6)
s.chip(ax+32, 456, "= COUNTA( B9# )")
s.t(ax+186, 475, "→ 4", 15, weight="700")
# #SPILL! note
s.add(f'<g transform="translate(60 472)"><path d="M10 1 L19.5 18 H0.5 Z" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>'
      f'<rect x="9.2" y="7" width="1.6" height="6" fill="{NAVY}"/><rect x="9.2" y="14.5" width="1.6" height="1.6" fill="{NAVY}"/></g>')
s.t(90, 486, "Blocked by data in the spill range?", 15, weight="700")
s.t(90, 506, "Excel shows #SPILL! in the entry cell", 13, GREY)
s.t(60, 566, "Grows and shrinks with the source: no pre-selection, no copying down.", 18, weight="700")
s.save(sys.argv[1])
