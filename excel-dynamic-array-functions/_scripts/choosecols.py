import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; DROP = "#EFEFEF"
s = Svg(1200, 680, "CHOOSECOLS keeps columns 1, 2, 3 and 7 of Data and drops the other three")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "CHOOSECOLS: keep only the columns you need", 0,
         "CHOOSECOLS returns the columns you list by number, in the order you list them.")
s.chip(60, 174, "= CHOOSECOLS( Data, 1, 2, 3, 7 )")
RH, DOT = 24, 18
cols = [("Date", 92, "start"), ("Region", 64, "start"), ("Salesperson", 88, "start"), ("Product", 110, "start"),
        ("Quantity", 64, "end"), ("Unit Price", 72, "end"), ("Revenue", 70, "end")]
rows = [("02-Mar-2026", "North", "Anke", "Laptop", "3", "950", "2,850"),
        ("05-Mar-2026", "North", "Anke", "Monitor", "6", "220", "1,320"), None,
        ("22-Mar-2026", "West", "Dirk", "Docking Station", "5", "180", "900")]
KEEP = [1, 2, 3, 7]
def table(x, y, idx, dim=()):
    """draw columns idx (1-based) of Data; returns (bottom, {col: (x, w)})"""
    pos = {}; cx = x
    for i in idx:
        n, w, a = cols[i-1]; d = i in dim
        s.rect(cx, y, w, RH, FADE if d else NAVY)
        s.t(cx+8 if a == "start" else cx+w-8, y+17, n, 12, "#FFFFFF", a, "700")
        yy = y+RH
        for r in rows:
            h = DOT if r is None else RH
            s.rect(cx, yy, w, h, DROP if d else CARD)
            if r is None: s.t(cx+w/2, yy+13, "⋮", 12, FADE, "middle")
            else: s.t(cx+8 if a == "start" else cx+w-8, yy+17, r[i-1], 12, FADE if d else NAVY, a)
            s.add(f'<line x1="{cx}" y1="{yy+h}" x2="{cx+w}" y2="{yy+h}" stroke="{LIGHT}"/>')
            yy += h
        pos[i] = (cx, w); cx += w
    s.rect(x, y, cx-x, yy-y, "none", LIGHT)
    return yy, pos
# source
SX, SY = 60, 262
s.t(SX, SY-34, "Data", 13, NAVY, weight="700", font=MONO)
bot, pos = table(SX, SY, range(1, 8), dim=(4, 5, 6))
for i, (cx, w) in pos.items():
    keep = i in KEEP
    s.add(f'<circle cx="{cx+w/2}" cy="{SY-14}" r="10" fill="{ORANGE if keep else LIGHT}"/>')
    s.t(cx+w/2, SY-9, str(i), 12, "#FFFFFF" if keep else GREY, "middle", "700")
x4 = pos[4][0]; x6 = pos[6][0]+pos[6][1]
s.add(f'<path d="M{x4+4} {bot+6} v6 H{x6-4} v-6" fill="none" stroke="{FADE}" stroke-width="1.4"/>')
s.t((x4+x6)/2, bot+30, "dropped", 13, GREY, "middle", "700")
# result
RX, RY = 60, 470
s.t(RX, RY-12, "result: 4 columns, same rows in the same order", 13, GREY, weight="700")
rbot, rpos = table(RX, RY, KEEP)
s.rect(RX, RY, sum(cols[i-1][1] for i in KEEP), rbot-RY, "none", SPILL, 0, 1.6)
for i in KEEP:
    a = pos[i][0]+pos[i][1]/2; b = rpos[i][0]+rpos[i][1]/2
    s.add(f'<path d="M{a} {bot+6} C {a} {bot+70 if i == 7 else bot+40}, {b} {RY-70}, {b} {RY-30}" fill="none" stroke="{GREY}" stroke-width="1.4" marker-end="url(#ah)"/>')
# inset
IX, IY, IW = 740, 214, 400
s.rect(IX, IY, IW, 398, CARD, LIGHT)
s.t(IX+20, IY+30, "Counting columns", 16, weight="700")
s.t(IX+20, IY+50, "positive from the left, negative from the right", 13, GREY)
BW = 44
for k in range(7):
    bx = IX+20+k*BW
    s.rect(bx, IY+62, BW, 26, CARD, LIGHT); s.t(bx+BW/2, IY+80, str(k+1), 13, NAVY, "middle", "700")
    s.t(bx+BW/2, IY+106, str(k-7).replace("-", "−"), 12, GREY, "middle")
s.t(IX+20+7*BW+10, IY+80, "Data", 12, NAVY, weight="700", font=MONO)
def mini(x, y, heads, vals):
    cx = x
    for c, (hd, w, a) in enumerate(heads):
        s.rect(cx, y, w, 22, NAVY); s.t(cx+8 if a == "start" else cx+w-8, y+15, hd, 11, "#FFFFFF", a, "700")
        for r, row in enumerate(vals):
            s.rect(cx, y+22+r*22, w, 22, CARD, LIGHT); s.t(cx+8 if a == "start" else cx+w-8, y+37+r*22, row[c], 11, anchor=a)
        cx += w
    s.rect(x, y, cx-x, 22*(len(vals)+1), "none", SPILL, 0, 1.4)
s.t(IX+20, IY+146, "Any order, repeats allowed", 15, weight="700")
s.t(IX+20, IY+168, "CHOOSECOLS( Data, 7, 1 )", 12, NAVY, weight="700", font=MONO)
mini(IX+220, IY+132, [("Revenue", 66, "end"), ("Date", 90, "start")], [("2,850", "02-Mar-2026"), ("1,320", "05-Mar-2026")])
s.t(IX+20, IY+262, "The last column, whatever the width", 15, weight="700")
s.t(IX+20, IY+284, "CHOOSECOLS( Data, -1 )", 12, NAVY, weight="700", font=MONO)
s.t(IX+20, IY+306, "−1 is always the right-most column.", 13, GREY)
mini(IX+20, IY+322, [("Revenue", 66, "end")], [("2,850",), ("1,320",)])
s.t(60, 650, "CHOOSECOLS picks columns only: the rows stay exactly as they are in Data.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
