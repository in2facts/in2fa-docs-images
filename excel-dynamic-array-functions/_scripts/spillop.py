import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; XG = "#217346"; RED = "#C0392B"
s = Svg(1200, 640, "The spill operator: B9# refers to the whole spill range")
s.header("Dynamic arrays", "Excel dynamic array functions", "The spill operator: B9#", 0,
         "Add # to the entry cell to refer to the whole spill range, however large it is right now.")

def panel(x, title, sub, names):
    s.rect(x, 170, 510, 400, CARD, LIGHT)
    s.t(x+24, 204, title, 20, weight="700")
    s.t(x+24, 226, sub, 14, GREY)
    gx, gy, RH, HH, ROWH = x+24, 246, 36, 24, 28
    cols = [("A", 60), ("B", 140), ("C", 60)]
    gw = RH + sum(w for _, w in cols)
    s.rect(gx, gy, gw, HH+7*ROWH, CARD, LIGHT)
    s.rect(gx, gy, gw, HH, "#EFEFEF"); s.rect(gx, gy, RH, HH+7*ROWH, "#EFEFEF")
    cx = gx+RH; bx = None
    for c, w in cols:
        if c == "B": bx = cx
        s.t(cx+w/2, gy+17, c, 12, GREY, "middle")
        s.add(f'<line x1="{cx}" y1="{gy}" x2="{cx}" y2="{gy+HH+7*ROWH}" stroke="{LIGHT}"/>')
        cx += w
    for r in range(7):
        y = gy+HH+r*ROWH
        s.t(gx+RH/2, y+19, str(8+r), 12, GREY, "middle")
        s.add(f'<line x1="{gx}" y1="{y}" x2="{gx+gw}" y2="{y}" stroke="{LIGHT}"/>')
    sy = gy+HH+ROWH
    for i, n in enumerate(names):
        new = n.endswith("*"); n = n.rstrip("*")
        if new: s.rect(bx+1, sy+i*ROWH+1, 138, ROWH-2, "#FDE9DC")
        s.t(bx+10, sy+i*ROWH+19, n, 14, weight="700" if new else "400")
    h = len(names)*ROWH
    s.rect(bx, sy, 140, h, "none", SPILL, 0, 1.6)
    s.rect(bx+1, sy+1, 138, ROWH-2, "none", XG, 0, 2.2)
    # brace labelled B9#
    bxr = gx+gw+14
    s.add(f'<path d="M{bxr} {sy+2} q8 0 8 8 V{sy+h/2-6} q0 6 6 6 q-6 0 -6 6 V{sy+h-10} q0 8 -8 8" fill="none" stroke="{ORANGE}" stroke-width="2"/>')
    s.t(bxr+20, sy+h/2+6, "B9#", 18, ORANGE, weight="700", font=MONO)
    s.t(bxr+20, sy+h/2+26, f"{len(names)} rows", 13, GREY)
    return gx, gy+HH+7*ROWH

gx, gb = panel(60, "Today", "the formula in B9 spills 4 names", ["Anna", "Ben", "Chris", "Diana"])
def result(x, y, formula, val, ok, note):
    w = s.chip(x, y, formula, 190)
    s.t(x+w+14, y+19, "→ " + str(val), 16, weight="700")
    mark, col = ("✓", XG) if ok else ("✗", RED)
    s.t(x+w+62, y+19, mark, 16, col, weight="700")
    if note: s.t(x+w+84, y+19, note, 13, GREY)
result(gx, gb+24, "= COUNTA( B9# )", 4, True, "")
result(gx, gb+62, "= COUNTA( B9:B12 )", 4, True, "")

gx2, gb2 = panel(630, "After the source grows", "a new salesperson, Eva, is added to tblSales", ["Anna", "Ben", "Chris", "Diana", "Eva*"])
result(gx2, gb2+24, "= COUNTA( B9# )", 5, True, "follows the spill")
result(gx2, gb2+62, "= COUNTA( B9:B12 )", 4, False, "fixed range misses Eva")

s.add(f'<line x1="580" y1="370" x2="620" y2="370" stroke="{GREY}" stroke-width="2" marker-end="url(#ah)"/>')
s.t(60, 608, "Point at the entry cell plus #, never at a fixed range, and every formula keeps up.", 18, weight="700")
s.save(sys.argv[1])
