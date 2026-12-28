import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"
s = Svg(1200, 600, "SORT( tblSales, 7, -1 ) sorts whole rows by the 7th column, highest revenue first")
s.header("Fundamentals", "Excel dynamic array functions", "SORT: whole rows, one key", 0,
         "SORT reorders complete rows by one column of the array, ascending or descending.")
cols = [("Date", 92, "start"), ("Salesperson", 92, "start"), ("Region", 62, "start"), ("Product", 70, "start"),
        ("Qty", 40, "end"), ("Price", 58, "end"), ("Revenue", 78, "end")]
TW = sum(w for _, w, _ in cols)
src = [("05-Jan-2026", "Anke", "North", "Laptop", "3", "950", "2,850"),
       ("23-Jan-2026", "Femke", "West", "Laptop", "4", "950", "3,800"),
       ("03-Feb-2026", "Els", "North", "Mouse", "18", "25", "450"),
       ("06-Feb-2026", "Anke", "East", "Laptop", "5", "950", "4,750"),
       ("12-Feb-2026", "Dirk", "South", "Laptop", "3", "950", "2,850"),
       ("24-Feb-2026", "Els", "North", "Laptop", "6", "950", "5,700")]
order = [5, 3, 1, 0, 4, 2]           # source index for each sorted row
HY, RH = 236, 28
TOP = 5                               # highlighted row (24-Feb, Els)

def table(x, rows, hl_row, spill=False):
    cx = x
    s.rect(x, HY, TW, RH, NAVY)
    for (name, w, anc) in cols:
        if name == "Revenue": s.rect(cx, HY+RH, w, RH*len(rows), HL)
        tx = cx+8 if anc == "start" else cx+w-8
        s.t(tx, HY+19, name, 13, "#FFFFFF", anc, "700")
        cx += w
    for r, row in enumerate(rows):
        y = HY + RH + r*RH
        if r == hl_row: s.rect(x, y, TW, RH, "none", ORANGE, 0, 2)
        cx = x
        for (name, w, anc), v in zip(cols, row):
            tx = cx+8 if anc == "start" else cx+w-8
            s.t(tx, y+19, v, 13, anchor=anc, weight="700" if r == hl_row else "400")
            cx += w
        s.add(f'<line x1="{x}" y1="{y+RH}" x2="{x+TW}" y2="{y+RH}" stroke="{LIGHT}"/>')
    s.rect(x, HY, TW, RH*(len(rows)+1), "none", SPILL if spill else LIGHT, 0, 1.6 if spill else 1)

LX, RX = 60, 1140 - TW
# column numbers above the source
cx = LX
for i, (name, w, _) in enumerate(cols):
    hot = i == 6
    s.add(f'<circle cx="{cx+w/2}" cy="{HY-16}" r="10" fill="{ORANGE if hot else LIGHT}"/>')
    s.t(cx+w/2, HY-12, str(i+1), 12, NAVY, "middle", "700")
    cx += w
s.t(LX, 192, "tblSales", 14, GREY, weight="700", font=MONO)
s.t(LX+TW, 192, "sort_index = 7 → Revenue", 13, ORANGE, "end", "700")
table(LX, src, TOP)
s.t(LX, HY+RH*7+26, "source rows, in date order", 13, GREY)

s.chip(RX, 176, "= SORT( tblSales, 7, -1 )")
s.t(RX+TW, 195, "-1 → descending", 13, ORANGE, "end", "700")
table(RX, [src[i] for i in order], 0, spill=True)
s.t(RX, HY+RH*7+26, "spilled result: highest revenue first", 13, GREY)
# connectors: each source row to its new position
for new, old in enumerate(order):
    y1 = HY + RH + old*RH + RH/2; y2 = HY + RH + new*RH + RH/2
    hot = old == TOP
    s.add(f'<path d="M{LX+TW+4} {y1} C {LX+TW+44} {y1}, {RX-44} {y2}, {RX-6} {y2}" fill="none" '
          f'stroke="{ORANGE if hot else "#A9AAAA"}" stroke-width="{2 if hot else 1.2}" marker-end="url(#ah)"/>')

# notes
for i, (head, txt) in enumerate([("Whole rows move", "every row keeps all of its values; ties keep their original order"),
                                 ("Counted from the array", "sort_index is the column number within tblSales, not the sheet column letter")]):
    y = 492 + i*30
    s.add(f'<circle cx="{LX+5}" cy="{y-5}" r="4" fill="{ORANGE}"/>')
    s.add(f'<text x="{LX+18}" y="{y}" font-size="15" fill="{NAVY}"><tspan font-weight="700">{head}:</tspan> {txt}</text>')
s.t(60, 576, "Add a transaction to tblSales and the sorted list grows with it.", 18, weight="700")
s.returns("TABLE", y=138)
s.save(sys.argv[1])
