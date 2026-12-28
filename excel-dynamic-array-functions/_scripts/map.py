import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; HL = "#FDE9DC"
s = Svg(1200, 680, "MAP runs LAMBDA( rev, rev * 1.21 ) once for every revenue value and spills the results in the same shape")
s.header("Text processing &amp; iteration", "Excel dynamic array functions", "MAP: run your rule on every element", 0,
         "MAP hands each value to a LAMBDA, one at a time, and returns the results in the same shape.")
s.chip(60, 160, "= MAP( tblSales[Revenue], LAMBDA( rev, rev * 1.21 ) )")
def arrow(x1, x2, y, c=GREY): s.add(f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{c}" stroke-width="1.4" marker-end="url(#ah)"/>')
data = [("2,850", "3,448.50"), ("1,100", "1,331.00"), ("500", "605.00"), ("720", "871.20"), ("1,900", "2,299.00"), None]
Y, RH = 246, 30
def column(x, w, head, vals, outline=None):
    s.rect(x, Y, w, RH, NAVY); s.t(x+w-10, Y+20, head, 12, "#FFFFFF", "end", "700")
    for k, v in enumerate(vals):
        h = 20 if v is None else RH; y = Y+RH+k*RH
        s.rect(x, y, w, h, CARD, LIGHT)
        s.t(x+w/2 if v is None else x+w-10, y+(14 if v is None else 20), "⋮" if v is None else v, 12, FADE if v is None else NAVY, "middle" if v is None else "end")
    bot = Y+RH+(len(vals)-1)*RH+20
    s.rect(x, Y, w, bot-Y, "none", outline or LIGHT, 0, 1.6 if outline else 1)
    return bot
# input
IX, IW = 60, 130
s.t(IX, Y-14, "tblSales[Revenue]", 12, NAVY, weight="700", font=MONO)
bot = column(IX, IW, "Revenue", [d[0] if d else None for d in data])
s.t(IX, bot+22, "30 values", 12, GREY)
# lambda box
LX, LW = 270, 330
s.t(LX, Y-14, "LAMBDA( rev, rev * 1.21 )", 12, NAVY, weight="700", font=MONO)
s.rect(LX, Y, LW, bot-Y, CARD, ORANGE, 6, 1.6)
s.t(LX+LW/2, Y+20, "the rule, run once per value", 12, ORANGE, "middle", "700")
for k, d in enumerate(data):
    y = Y+RH+k*RH+RH/2
    if d is None: s.t(LX+LW/2, Y+RH+k*RH+14, "⋮", 12, FADE, "middle"); continue
    s.t(LX+24, y+4, "rev =", 12, GREY, font=MONO)
    s.t(LX+70, y+4, d[0], 12, NAVY, weight="700")
    s.t(LX+150, y+4, f"→  {d[0]} × 1.21", 12, NAVY)
    arrow(IX+IW+6, LX-6, y); arrow(LX+LW+6, 690-6, y, SPILL)
# result
RX, RW = 690, 160
s.t(RX, Y-14, "spilled result", 12, GREY, weight="700")
column(RX, RW, "Revenue incl. VAT", [d[1] if d else None for d in data], SPILL)
s.t(RX, bot+22, "30 results", 12, GREY)
# shape note
NX = 900
s.rect(NX, Y, 240, 150, CARD, LIGHT)
s.t(NX+20, Y+32, "Same shape in and out", 15, weight="700")
s.t(NX+20, Y+58, "30 values in, 30 results out,", 13, GREY)
s.t(NX+20, Y+78, "in the same order.", 13, GREY)
s.t(NX+20, Y+108, "No helper column,", 13, GREY)
s.t(NX+20, Y+128, "no fill-down.", 13, GREY)
# two arrays strip
SY = 490
s.rect(60, SY, 1080, 130, CARD, LIGHT)
s.t(84, SY+30, "Two arrays: one value from each, per position", 15, weight="700")
s.t(84, SY+54, "MAP( tblSales[Quantity], tblSales[Unit Price], LAMBDA( qty, price, qty * price * 1.21 ) )", 12, NAVY, font=MONO)
def mini(x, y, vals, ws, fill=CARD):
    cx = x
    for v, w in zip(vals, ws):
        s.rect(cx, y, w, 24, fill, LIGHT); s.t(cx+w-8, y+16, v, 12, NAVY, "end", "700" if fill != CARD else "400"); cx += w
for k, (q, p, r) in enumerate([("3", "950", "3,448.50"), ("5", "220", "1,331.00")]):
    y = SY+66+k*24
    s.t(84, y+16, "qty, price", 12, GREY, font=MONO) if k == 0 else None
    mini(180, y, [q, p], [50, 70])
    arrow(310, 380, y+12)
    s.t(330, y-2 if k == 0 else y+28, "", 1)
    mini(390, y, [r], [90])
s.t(500, SY+88, "3 × 950 × 1.21 = 3,448.50", 13, GREY)
s.t(500, SY+108, "5 × 220 × 1.21 = 1,331.00", 13, GREY)
s.t(60, 656, "MAP repeats your LAMBDA for every element: the rule is written once.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
