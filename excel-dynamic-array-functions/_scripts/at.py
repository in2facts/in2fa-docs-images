import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; XG = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 650, "Implicit intersection: the @ operator collapses a column to one row-aligned value")
s.header("Dynamic arrays", "Excel dynamic array functions", "Implicit intersection: the @ operator", 0,
         "@ collapses a column to the one value on the formula's own row: the opposite of spilling.")
data = [("Anna", 450), ("Ben", 300), ("Chris", 520), ("Diana", 180), ("Eva", 390)]
RH, HH, ROWH = 36, 24, 30
cols = [("A", 120), ("B", 100), ("C", 36), ("D", 110)]

def grid(x, y, hl_rows, results, entry_row):
    gw = RH + sum(w for _, w in cols)
    s.rect(x, y, gw, HH+6*ROWH, CARD, LIGHT)
    s.rect(x, y, gw, HH, "#EFEFEF"); s.rect(x, y, RH, HH+6*ROWH, "#EFEFEF")
    cx, pos = x+RH, {}
    for c, w in cols:
        pos[c] = (cx, w)
        s.t(cx+w/2, y+17, c, 12, GREY, "middle")
        s.add(f'<line x1="{cx}" y1="{y}" x2="{cx}" y2="{y+HH+6*ROWH}" stroke="{LIGHT}"/>')
        cx += w
    for r in range(6):
        ry = y+HH+r*ROWH
        s.t(x+RH/2, ry+20, str(1+r), 12, GREY, "middle")
        s.add(f'<line x1="{x}" y1="{ry}" x2="{x+gw}" y2="{ry}" stroke="{LIGHT}"/>')
    ax, aw = pos["A"]; bx, bw = pos["B"]; dx, dw = pos["D"]
    ty = y+HH
    s.rect(ax, ty, aw+bw, ROWH, NAVY)
    s.t(ax+10, ty+20, "Salesperson", 14, "#FFFFFF", weight="700")
    s.t(bx+bw-10, ty+20, "Revenue", 14, "#FFFFFF", "end", "700")
    for i, (n, v) in enumerate(data):
        ry = ty+(i+1)*ROWH
        if (i+2) in hl_rows: s.rect(bx+1, ry+1, bw-2, ROWH-2, HL)
        s.t(ax+10, ry+20, n, 14)
        s.t(bx+bw-10, ry+20, str(v), 14, anchor="end")
    for r, v in results.items():
        ry = ty+(r-1)*ROWH
        s.t(dx+dw-10, ry+20, str(v), 14, anchor="end", weight="700")
    ey = ty+(entry_row-1)*ROWH
    if len(results) > 1:
        s.rect(dx, ey, dw, len(results)*ROWH, "none", SPILL, 0, 1.6)
    s.rect(dx+1, ey+1, dw-2, ROWH-2, "none", XG, 0, 2.2)
    return pos, ty

def panel(x, title, sub):
    s.rect(x, 170, 510, 410, CARD, LIGHT)
    s.t(x+24, 204, title, 20, weight="700")
    s.t(x+24, 226, sub, 14, GREY)

def result(x, y, formula, val, ok, note):
    w = s.chip(x, y, formula)
    mark, col = ("✓", XG) if ok else ("✗", RED)
    s.t(x, y+52, mark, 16, col, weight="700")
    s.t(x+22, y+52, val, 15, weight="700")
    s.t(x+22, y+72, note, 13, GREY)

# left: without @
panel(60, "Without @: the whole column", "the formula receives all five revenues")
pos, ty = grid(84, 246, {2, 3, 4, 5, 6}, {2: 180, 3: 300, 4: 390, 5: 450, 6: 520}, 2)
bx, bw = pos["B"]; dx, dw = pos["D"]
s.add(f'<path d="M{bx+bw+4} {ty+ROWH+8} V{ty+6*ROWH-8}" stroke="{ORANGE}" stroke-width="2"/>')
s.add(f'<line x1="{bx+bw+6}" y1="{ty+3.5*ROWH}" x2="{dx-6}" y2="{ty+3.5*ROWH}" stroke="{ORANGE}" stroke-width="2" marker-end="url(#ah)"/>')
result(84, 486, "= SORT( tblSales[Revenue] )", "5 values, spilled", True, "SORT gets the full column and spills the sorted list")

# right: with @
panel(630, "With @: one row-aligned value", "the formula in row 4 sees only row 4")
pos, ty = grid(654, 246, {4}, {4: 520}, 4)
bx, bw = pos["B"]; dx, dw = pos["D"]
ry = ty+3*ROWH
s.rect(pos["A"][0], ry, sum(w for _, w in cols), ROWH, "none", ORANGE, 0, 1.4)
s.add(f'<line x1="{bx+bw+4}" y1="{ry+ROWH/2}" x2="{dx-6}" y2="{ry+ROWH/2}" stroke="{ORANGE}" stroke-width="2" marker-end="url(#ah)"/>')
s.t(pos["D"][0]+pos["D"][1]+14, ry+20, "same row", 13, ORANGE, weight="700")
# the [Revenue] column crossing the row: the intersection
s.add(f'<rect x="{bx+1}" y="{ty+1}" width="{bw-2}" height="{6*ROWH-2}" fill="none" stroke="{ORANGE}" stroke-width="1.4" stroke-dasharray="5 3"/>')
s.rect(bx+1, ry+1, bw-2, ROWH-2, "#F8C9A8")
s.t(bx+bw-10, ry+20, "520", 14, anchor="end", weight="700")
s.rect(bx, ry, bw, ROWH, "none", NAVY, 0, 2.4)
px, py = bx+bw/2, ty+6*ROWH+8
s.add(f'<line x1="{px}" y1="{py}" x2="{px}" y2="{ry+ROWH+4}" stroke="{NAVY}" stroke-width="1.4" marker-end="url(#ah)"/>')
s.rect(px-48, py, 96, 20, NAVY, None, 10)
s.t(px, py+14.5, "Intersection", 12, "#FFFFFF", "middle", "700")
result(654, 486, "= SORT( tblSales[@Revenue] )", "1 value: no spill, no error", False, "nothing on screen says something is wrong")

s.t(60, 618, "@ collapses, # expands: one character apart, opposite directions.", 18, weight="700")
s.save(sys.argv[1])
