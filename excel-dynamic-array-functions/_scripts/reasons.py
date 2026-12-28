import sys; sys.path.insert(0, sys.argv[2])
from house import *
s = Svg(1200, 670, "Three reasons to use a defined name")
s.header("Range names", "Excel dynamic array functions", "Three reasons to use a defined name", 610,
         "All three are created the same way in the Name Manager. What differs is the job the name does.")
cards = [
    (tag_icon, "Alias", "Stands in for a fixed address", "TaxRate = $B$2",
     ["Readable formulas", "Change the address in one place"]),
    (fx_icon, "Function", "Returns values", "= udf_YTD",
     ["Central maintenance", "Automatic documentation", "Backup of the logic"]),
    (action_icon, "Function", "Performs actions", "cse_bu_sales",
     ["Dynamic feed for charts", "Dynamic feed for the camera tool", "Dynamic functions"]),
]
for i, (icon, title, sub, chip, bullets) in enumerate(cards):
    x = 60 + i*365
    s.rect(x, 170, 350, 238, CARD, LIGHT)
    s.num(x+30, 204, i+1)
    icon(s, x+300, 189)
    s.t(x+54, 211, title, 22, weight="700")
    s.t(x+24, 244, sub, 15, ORANGE, weight="700")
    s.chip(x+24, 262, chip)
    for j, b in enumerate(bullets):
        y = 330 + j*30
        s.add(f'<circle cx="{x+30}" cy="{y-5}" r="3.5" fill="{ORANGE}"/>')
        s.t(x+44, y, b, 15)

# values vs actions comparison
y0 = 446
s.t(60, y0, "Values or actions?", 20, weight="700")
s.t(250, y0, "Every function can be sorted three ways", 15, GREY)
# pile of functions
s.t(130, y0+62, "fx", 38, NAVY, "middle", font="Cambria, 'Times New Roman', serif", style="italic")
sheets = [(0, -1.5, ORANGE), (3, 1, CARD), (-2, -0.5, CARD), (2, 1.5, CARD), (-3, -1, CARD), (1, 0.5, CARD), (-1, -1, CARD), (2, 1, ORANGE)]
for k, (dx, rot, fill) in enumerate(sheets):
    yy = y0 + 136 - k*9
    stroke = "#D9783A" if fill == ORANGE else "#A9AAAA"
    s.add(f'<rect x="{74+dx}" y="{yy}" width="112" height="9" rx="1.5" fill="{fill}" stroke="{stroke}" stroke-width="1" transform="rotate({rot} 130 {yy+4.5})"/>')
s.add(f'<line x1="200" y1="{y0+88}" x2="240" y2="{y0+88}" stroke="{GREY}" stroke-width="1.8" marker-end="url(#ah)"/>')
rows = [("Volatile", "Non-volatile"), ("Aggregate functions", "Iterate functions"), ("Non-array", "Array")]
tx, cw = 250, 445
s.rect(tx, y0+16, 2*cw, 36, NAVY)
s.t(tx+20, y0+40, "Function returns values", 15, "#FFFFFF", weight="700")
s.t(tx+cw+20, y0+40, "Function performs actions", 15, "#FFFFFF", weight="700")
for r, (a, b) in enumerate(rows):
    y = y0 + 52 + r*36
    s.rect(tx, y, 2*cw, 36, CARD if r % 2 == 0 else BG, None)
    s.t(tx+20, y+24, a, 15); s.t(tx+cw+20, y+24, b, 15)
    s.add(f'<line x1="{tx}" y1="{y+36}" x2="{tx+2*cw}" y2="{y+36}" stroke="{LIGHT}"/>')
s.add(f'<line x1="{tx+cw}" y1="{y0+16}" x2="{tx+cw}" y2="{y0+16+36*4}" stroke="{LIGHT}"/>')
s.rect(tx, y0+16, 2*cw, 36*4, "none", LIGHT)
s.t(60, 646, "One dialog, three jobs: know which one you are building.", 18, weight="700")
s.save(sys.argv[1])
