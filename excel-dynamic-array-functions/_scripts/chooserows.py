import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; XG = "#EDEDED"
s = Svg(1200, 680, "CHOOSEROWS picks the first five rows with 1 to 5 and the last three rows with -3, -2, -1")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "CHOOSEROWS: pick rows by position", 0,
         "Positive numbers count from the top, negative numbers from the bottom.")
first = [("02-Mar-2026", "North", "Anke", "Laptop", "3", "950", "2,850"),
         ("05-Mar-2026", "North", "Anke", "Monitor", "6", "220", "1,320"),
         ("09-Mar-2026", "North", "Els", "Mouse", "25", "25", "625"),
         ("12-Mar-2026", "North", "Els", "Docking Station", "4", "180", "720"),
         ("16-Mar-2026", "North", "Anke", "Webcam", "10", "75", "750")]
last = [("05-Mar-2026", "West", "Dirk", "Laptop", "2", "950", "1,900"),
        ("12-Mar-2026", "West", "Femke", "Monitor", "8", "220", "1,760"),
        ("22-Mar-2026", "West", "Dirk", "Docking Station", "5", "180", "900")]
heads = ["Date", "Region", "Salesperson", "Product", "Quantity", "Unit Price", "Revenue"]
anch = ["start"]*4 + ["end"]*3
def table(x, y, widths, rows, RH, fs, color=None):
    cx = x
    for h, w, a in zip(heads, widths, anch):
        s.rect(cx, y, w, RH, NAVY); s.t(cx+7 if a == "start" else cx+w-7, y+RH-7, h, fs, "#FFFFFF", a, "700"); cx += w
    yy = y+RH; tops = []
    for r in rows:
        h = 18 if r is None else RH
        tops.append(yy)
        s.rect(x, yy, cx-x, h, CARD)
        if r is None:
            c2 = x
            for w in widths: s.t(c2+w/2, yy+13, "⋮", 12, FADE, "middle"); c2 += w
        else:
            c2 = x
            for v, w, a in zip(r, widths, anch): s.t(c2+7 if a == "start" else c2+w-7, yy+RH-7, v, fs, anchor=a); c2 += w
        s.add(f'<line x1="{x}" y1="{yy+h}" x2="{cx}" y2="{yy+h}" stroke="{LIGHT}"/>')
        yy += h
    s.rect(x, y, cx-x, yy-y, "none", color or LIGHT, 0, 1.6 if color else 1)
    return yy, tops, cx
# Data with both indexes
DX, DY, RH = 140, 248, 24
W = [80, 50, 74, 100, 54, 60, 56]
s.t(60, DY-14, "Data", 13, NAVY, weight="700", font=MONO); s.t(100, DY-14, "· 24 rows", 13, GREY)
rows = first + [None] + last
bot, tops, right = table(DX, DY, W, rows, RH, 12)
pos = ["1", "2", "3", "4", "5", None, "22", "23", "24"]
neg = ["−24", "−23", "−22", "−21", "−20", None, "−3", "−2", "−1"]
s.rect(60, DY, 38, RH, XG, LIGHT); s.t(79, DY+17, "+", 13, GREY, "middle", "700")
s.rect(98, DY, 38, RH, XG, LIGHT); s.t(117, DY+17, "−", 13, GREY, "middle", "700")
for k, (p, n, t) in enumerate(zip(pos, neg, tops)):
    h = 18 if p is None else RH
    s.rect(60, t, 38, h, XG, LIGHT); s.rect(98, t, 38, h, XG, LIGHT)
    if p is None:
        s.t(79, t+13, "⋮", 12, FADE, "middle"); s.t(117, t+13, "⋮", 12, FADE, "middle"); continue
    hit_p, hit_n = k < 5, k > 5
    if hit_p: s.add(f'<circle cx="79" cy="{t+12}" r="10" fill="{ORANGE}"/>')
    if hit_n: s.add(f'<circle cx="117" cy="{t+12}" r="11" fill="{SPILL}"/>')
    s.t(79, t+16, p, 11, "#FFFFFF" if hit_p else GREY, "middle", "700" if hit_p else "400")
    s.t(117, t+16, n, 11, "#FFFFFF" if hit_n else GREY, "middle", "700" if hit_n else "400")
s.rect(DX, tops[0], right-DX, 5*RH, "none", ORANGE, 0, 2.4)
s.rect(DX, tops[6], right-DX, 3*RH, "none", SPILL, 0, 2.4)
# results
RX = 690
W2 = [76, 46, 72, 96, 50, 54, 52]
s.chip(RX, 214, "= CHOOSEROWS( Data, 1, 2, 3, 4, 5 )", fill="#FDE9DC")
b1, _, _ = table(RX, 254, W2, first, 22, 11, ORANGE)
s.t(RX, b1+20, "the first 5 rows, all 7 columns", 12, GREY)
s.chip(RX, 420, "= CHOOSEROWS( Data, -3, -2, -1 )")
b2, _, _ = table(RX, 460, W2, last, 22, 11, SPILL)
s.t(RX, b2+20, "the last 3 rows, however long Data is", 12, GREY)
m1 = tops[0]+2.5*RH; m2 = tops[6]+1.5*RH
s.add(f'<path d="M{right+8} {m1} C {right+40} {m1}, {RX-50} {254+66}, {RX-10} {254+66}" fill="none" stroke="{ORANGE}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.add(f'<path d="M{right+8} {m2} C {right+40} {m2}, {RX-50} {460+44}, {RX-10} {460+44}" fill="none" stroke="{SPILL}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(60, 650, "−1 is always the last row: negative numbers keep working as Data grows.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
