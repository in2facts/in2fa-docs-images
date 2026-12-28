import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; RED = "#C0392B"
s = Svg(1200, 640, "SORTBY returns one array, ordered by another array paired row by row")
s.header("Fundamentals", "Excel dynamic array functions", "SORTBY: show one column, sort by another", 0,
         "The array you return and the array you sort by are different; SORTBY pairs them row by row.")
RH = 28
def chip(x, y, txt, size=13):
    w = len(txt)*size*0.6 + 20
    s.rect(x, y, w, 28, BLUE, None, 4); s.t(x+10, y+19, txt, size, font=MONO)
def col(x, y, head, vals, w, key=False, spill=False, anchor="start", label=None, sub=None):
    if label: s.t(x, y-26, label, 12, ORANGE if key else NAVY, weight="700")
    if sub: s.t(x, y-10, sub, 11, GREY)
    s.rect(x, y, w, RH, NAVY); s.t(x+10 if anchor == "start" else x+w-10, y+19, head, 13, "#FFFFFF", anchor, "700")
    for i, v in enumerate(vals):
        yy = y+RH+i*RH
        s.rect(x, yy, w, RH, HL if key else CARD, LIGHT)
        s.t(x+10 if anchor == "start" else x+w-10, yy+19, v, 13, anchor=anchor)
    s.rect(x, y, w, RH*(len(vals)+1), "none", SPILL if spill else LIGHT, 0, 1.6 if spill else 1)
def res(x, y, vals, ghosts, w):
    for i, v in enumerate(vals):
        yy = y+i*RH
        s.rect(x, yy, w, RH, CARD, LIGHT); s.t(x+10, yy+19, v, 13)
        s.t(x+w+10, yy+19, ghosts[i], 12, FADE)
    s.rect(x, y, w, RH*len(vals), "none", SPILL, 0, 1.6)
def arrow(x1, x2, y):
    s.add(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{GREY}" stroke-width="1.8" marker-end="url(#ah)"/>')

for x0, n, t, sub in [(60, 1, "One table", "return Product, order by Revenue"),
                      (630, 2, "Two tables", "return Region, order by a priority kept elsewhere")]:
    s.rect(x0, 170, 510, 400, CARD, LIGHT)
    s.num(x0+30, 204, n); s.t(x0+52, 211, t, 20, weight="700"); s.t(x0+24, 236, sub, 14, GREY)

# panel 1
x0, Y = 60, 318
chip(x0+24, 250, "= SORTBY( tblSales[Product], tblSales[Revenue], -1 )", 12.5)
prods = ["Monitor", "Laptop", "Mouse", "Laptop", "Webcam"]; revs = ["1,100", "2,850", "500", "5,700", "240"]
col(x0+24, Y, "Product", prods, 104, label="array", sub="returned")
col(x0+128, Y, "Revenue", revs, 78, key=True, anchor="end", label="by_array1", sub="sorted on, -1")
arrow(x0+214, x0+262, Y+RH*3.5)
s.t(x0+322, Y+RH-10, "spilled result", 11, GREY, "middle")
res(x0+270, Y+RH, ["Laptop", "Laptop", "Monitor", "Mouse", "Webcam"], ["5,700", "2,850", "1,100", "500", "240"], 104)
s.t(x0+24, 524, "Only Product is returned; Revenue just decides the order.", 13)
s.t(x0+24, 544, "SORT( tblSales[Product], 1, -1 ) would sort alphabetically instead", 12, GREY, font=MONO)

# panel 2
x0 = 630
chip(x0+24, 250, "= SORTBY( tblRegions[Region], tblRegionPriority[Priority] )", 12)
regs = ["North", "South", "East", "West"]; pri = ["2", "4", "1", "3"]
col(x0+24, Y, "Region", regs, 92, label="tblRegions", sub="Overview sheet")
col(x0+176, Y, "Priority", pri, 76, key=True, anchor="end", label="tblRegionPriority", sub="Strategy sheet")
for i in range(4):
    yy = Y+RH+i*RH+RH/2
    s.add(f'<line x1="{x0+120}" y1="{yy}" x2="{x0+172}" y2="{yy}" stroke="{ORANGE}" stroke-width="1.4" stroke-dasharray="3 3"/>')
s.t(x0+146, Y+RH*5+18, "row = row", 11, ORANGE, "middle", "700")
arrow(x0+258, x0+300, Y+RH*3)
s.t(x0+354, Y+RH-10, "spilled result", 11, GREY, "middle")
res(x0+308, Y+RH, ["East", "North", "West", "South"], ["1", "2", "3", "4"], 92)
s.add(f'<g transform="translate({x0+24} 510)"><path d="M10 1 L19.5 18 H0.5 Z" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>'
      f'<rect x="9.2" y="7" width="1.6" height="6" fill="{NAVY}"/><rect x="9.2" y="14.5" width="1.6" height="1.6" fill="{NAVY}"/></g>')
s.t(x0+54, 524, "Paired by position, never by name.", 13, weight="700")
s.t(x0+54, 544, "Keep both tables in the same row order.", 13, GREY)

s.t(60, 612, "Show one column, sort by another, even when it lives in a different table.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
