import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"
s = Svg(1200, 620, "UNIQUE returns the distinct values, or with exactly_once only the values that occur once")
s.header("Fundamentals", "Excel dynamic array functions", "UNIQUE: distinct or unique", 0,
         "By default UNIQUE spills every distinct value; with exactly_once it keeps only the values that occur once.")
src = ["North", "South", "East", "North", "West", "South", "North", "South"]
counts = {"North": 3, "South": 3, "East": 1, "West": 1}
sx, sy, RW, RHt = 60, 196, 220, 30
s.t(sx, sy-12, "tblSales[Region]", 13, GREY, weight="700", font=MONO)
s.rect(sx, sy, RW, RHt, NAVY); s.t(sx+14, sy+20, "Region", 15, "#FFFFFF", weight="700")
seen, first = set(), {}
for i, r in enumerate(src):
    y = sy + RHt + i*RHt
    s.rect(sx, y, RW, RHt, CARD if i % 2 == 0 else BG)
    s.add(f'<line x1="{sx}" y1="{y+RHt}" x2="{sx+RW}" y2="{y+RHt}" stroke="{LIGHT}"/>')
    if r not in seen:
        seen.add(r); first[r] = y + RHt/2
        s.add(f'<circle cx="{sx+16}" cy="{y+15}" r="4" fill="{ORANGE}"/>')
        s.t(sx+30, y+20, r, 15, weight="700")
        s.t(sx+RW-12, y+20, f"×{counts[r]}", 13, GREY, "end")
    else:
        s.t(sx+30, y+20, r, 15, FADE)
s.rect(sx, sy, RW, RHt*9, "none", LIGHT)
s.add(f'<circle cx="{sx+6}" cy="{sy+RHt*9+22}" r="4" fill="{ORANGE}"/>')
s.t(sx+16, sy+RHt*9+27, "first appearance", 13, GREY)

def block(x, title, formula, chip_w, items, cap):
    s.t(x, 204, title, 18, weight="700")
    s.chip(x, 216, formula, chip_w)
    ys = {}
    for i, n in enumerate(items):
        y = 262 + i*RHt
        s.rect(x, y, 150, RHt, CARD, LIGHT); s.t(x+14, y+20, n, 15)
        ys[n] = y + RHt/2
    s.rect(x, 262, 150, RHt*len(items), "none", SPILL, 0, 1.6)
    s.t(x, 262 + RHt*len(items) + 26, cap, 13, GREY)
    return ys

ya = block(470, "Every distinct value", "= UNIQUE( tblSales[Region] )", None,
           ["North", "South", "East", "West"], "in order of first appearance, not sorted")
for r, yt in ya.items():
    y0 = first[r]
    s.add(f'<path d="M{sx+RW+4} {y0} C {sx+RW+90} {y0}, {470-90} {yt}, {466} {yt}" fill="none" stroke="{ORANGE}" stroke-width="1.4" marker-end="url(#ah)"/>')
block(815, "Only the values that occur once", "= UNIQUE( tblSales[Region], , TRUE )", None,
      ["East", "West"], "third argument exactly_once = TRUE")

# sort note
s.rect(470, 460, 670, 84, CARD, LIGHT)
s.t(490, 490, "UNIQUE does not sort. Wrap it in SORT for an A→Z list:", 15, weight="700")
w = s.chip(490, 504, "= SORT( UNIQUE( tblSales[Salesperson] ) )")
s.t(490 + w + 14, 523, "→ Anke, Bram, Carla, Dirk, Els, Femke", 14)
s.t(60, 592, "New values in the source extend the spilled list automatically.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
