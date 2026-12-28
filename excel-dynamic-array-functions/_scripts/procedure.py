import sys; sys.path.insert(0, sys.argv[2])
from house import *
s = Svg(1200, 630, "Create a defined name in three steps")
s.header("Range names", "Excel dynamic array functions", "Create a defined name in three steps", 640,
         "Build and test the formula in a cell first, then move it into the Name Manager.")
def check(x, y, q, a, note=None):
    s.add(f'<circle cx="{x+10}" cy="{y-5}" r="10" fill="{NAVY}"/>')
    s.t(x+10, y, "?", 14, "#FFFFFF", "middle", "700")
    s.t(x+30, y, q, 16, ORANGE, weight="700")
    s.add(f'<g transform="translate({x} {y+14})"><path d="M10 1 L19.5 18 H0.5 Z" fill="none" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>'
          f'<rect x="9.2" y="7" width="1.6" height="6" fill="{NAVY}"/><rect x="9.2" y="14.5" width="1.6" height="1.6" fill="{NAVY}"/></g>')
    s.t(x+30, y+30, a, 15)
    if note: s.t(x+30, y+50, note, 13, GREY)
W = 350
for i, title in enumerate(["Write the formula", "Place it in the Name Manager", "Use the name in an object"]):
    x = 60 + i*365
    s.rect(x, 170, W, 370, CARD, LIGHT)
    s.num(x+30, 204, i+1)
    s.t(x+54, 211, title, 20, weight="700")

# step 1: formula bar
x = 60
s.t(x+24, 244, "Type it in a cell, as usual", 15, GREY)
s.rect(x+24, 262, 302, 34, CARD, GREY)
s.add(f'<line x1="{x+62}" y1="{262}" x2="{x+62}" y2="{296}" stroke="{LIGHT}"/>')
s.t(x+43, 285, "fx", 16, NAVY, "middle", font="Cambria, 'Times New Roman', serif", style="italic")
s.t(x+74, 285, "= SUM( IF( …", 15, font=MONO)
s.add(f'<rect x="{x+190}" y="268" width="1.6" height="22" fill="{NAVY}"/>')
check(x+24, 450, "Returns a value?", "Validate it yourself", "check the result in the cell")

# step 2: sub-steps with keys
x = 425
subs = [("a", "Copy it from the formula bar", ["Ctrl", "C"]),
        ("b", "Leave the cell unchanged", ["Esc"]),
        ("c", "Open the Name Manager", ["Ctrl", "F3"]),
        ("d", "Create a new name", ["New…"]),
        ("e", "Paste it into Refers to", ["Ctrl", "V"])]
for j, (l, txt, keys) in enumerate(subs):
    y = 250 + j*34
    s.t(x+24, y, l + ".", 15, GREY, weight="700")
    s.t(x+44, y, txt, 15)
    kx = x + W - 20
    for k in reversed(keys):
        w = len(k)*8 + 16
        kx -= w
        s.key(kx, y-17, k)
        kx -= 6
check(x+24, 450, "Performs an action?", "Let the Name Manager validate it", "click in Refers to: Excel outlines the range")

# step 3: objects
x = 790
s.t(x+24, 244, "Anywhere a reference is accepted", 15, GREY)
for j, (obj, chip) in enumerate([("A formula", "= udf_YTD"), ("A chart series", "cse_bu_sales"),
                                  ("A PivotTable source", "cse_bu_sales")]):
    y = 290 + j*66
    s.t(x+24, y, obj, 15, weight="700")
    s.chip(x+24, y+8, chip)

s.t(60, 596, "Validate values in the cell, actions in the Name Manager.", 18, weight="700")
s.save(sys.argv[1])
