import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"
s = Svg(1200, 710, "Combining formulas: nesting or chaining, and the errors when they don't line up")
s.header("Dynamic arrays", "Excel dynamic array functions", "Combining formulas without errors", 0,
         "Nest the steps in one cell, or chain them with #. Then check the shapes before you combine.")

def arr(x1, y, x2, label=None):
    s.add(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{GREY}" stroke-width="1.8" marker-end="url(#ah)"/>')
    if label: s.t((x1+x2)/2, y-8, label, 13, ORANGE, "middle", "700", font=MONO)
def pill(x, y, txt, w):
    s.rect(x, y-15, w, 30, BLUE, None, 15); s.t(x+w/2, y+5, txt, 12, anchor="middle", font=MONO)
def box(x, y, txt, w):
    s.rect(x, y-16, w, 32, NAVY, None, 4); s.t(x+w/2, y+5, txt, 13, "#FFFFFF", "middle", "700")
def col(x, items, label=None, cell=None):
    top = 276
    for i, n in enumerate(items):
        s.rect(x, top+i*24, 84, 24, CARD, LIGHT)
        s.t(x+10, top+i*24+17, n, 13)
    s.rect(x, top, 84, 24*len(items), "none", SPILL, 0, 1.5)
    if label:
        s.t(x+42, top-24, cell, 12, GREY, "middle", "700")
        s.t(x+42, top-8, label, 12, anchor="middle", font=MONO)

for x0, title, sub in [(60, "Nesting", "every step in one formula, in one cell"),
                       (630, "Chaining with #", "each step spills; the next one reads it with #")]:
    s.rect(x0, 170, 510, 262, CARD, LIGHT)
    s.t(x0+24, 204, title, 20, weight="700"); s.t(x0+24, 226, sub, 14, GREY)

# nesting
x0, cy = 60, 324
pill(x0+20, cy, "tblSales[Salesperson]", 168)
arr(x0+192, cy, x0+214)
s.rect(x0+218, 282, 172, 84, "none", ORANGE, 8, 1.5)
s.add(f'<rect x="{x0+218}" y="282" width="172" height="84" rx="8" fill="none" stroke="{ORANGE}" stroke-width="1.5" stroke-dasharray="5 4"/>')
s.p.pop(-2)
s.t(x0+304, 272, "one cell", 12, ORANGE, "middle", "700")
box(x0+228, cy, "UNIQUE", 72); arr(x0+302, cy, x0+312); box(x0+314, cy, "SORT", 66)
arr(x0+392, cy, x0+406)
col(x0+410, ["Anna", "Ben", "Chris", "Diana"])
s.t(x0+24, 412, "= SORT( UNIQUE( tblSales[Salesperson] ) )", 13, font=MONO)

# chaining
x0 = 630
pill(x0+20, cy, "tblSales[Salesperson]", 168)
arr(x0+192, cy, x0+214)
col(x0+218, ["Diana", "Ben", "Anna", "Chris"], "= UNIQUE( … )", "B2")
arr(x0+306, cy, x0+398, "B2#")
col(x0+402, ["Anna", "Ben", "Chris", "Diana"], "= SORT( B2# )", "D2")
s.t(x0+24, 412, "every intermediate result is visible and auditable", 13, GREY)

# errors
s.t(60, 472, "When the combination doesn't line up", 20, weight="700")
errs = [("#SPILL!", ["Cells in the way, an Excel table", "or a merged cell"], "Clear the blocking cells"),
        ("#REF!", ["The # anchor cell no longer", "exists"], "Re-create the source formula"),
        ("#N/A", ["Two arrays with incompatible", "shapes: missing cells padded"], "Match the rows and columns"),
        ("#CALC!", ["An empty array, e.g. FILTER", "with no matches"], "Supply if_empty")]
for i, (code, cause, fix) in enumerate(errs):
    x = 60 + i*275
    s.rect(x, 490, 255, 152, CARD, LIGHT)
    s.t(x+20, 526, code, 22, ORANGE, weight="700", font=MONO)
    for j, line in enumerate(cause):
        s.t(x+20, 556+j*19, line, 14)
    s.t(x+20, 622, "Fix: " + fix, 14, weight="700")
s.t(60, 684, "Single rows or columns broadcast; any other mismatch is an error.", 18, weight="700")
s.save(sys.argv[1])
