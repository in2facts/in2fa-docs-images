import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"
s = Svg(1200, 680, "REDUCE runs the same accumulator steps as SCAN but returns only the final value, 1,957.75")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "REDUCE: many values in, one value out", 0,
         "REDUCE carries an accumulator through the array like SCAN, but returns only the final value.")
s.chip(60, 160, "= REDUCE( 0, Bonus( tblData[Revenue] ), LAMBDA( acc, val, acc + val ) )")
def arrow(x1, x2, y, c=GREY): s.add(f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{c}" stroke-width="1.4" marker-end="url(#ah)"/>')
val = ["285.00", "237.50", "190.00", "142.50", "142.50", None, "44.00"]
acc = ["0", "285.00", "522.50", "712.50", "855.00", None, "1,913.75"]
res = ["285.00", "522.50", "712.50", "855.00", "997.50", None, "1,957.75"]
Y, RH = 236, 30
ys = []; y = Y+RH
for v in val:
    h = 20 if v is None else RH; ys.append((y, h)); y += h
bot = y
IX, IW = 60, 130
s.t(IX, Y-14, "Bonus( tblData[Revenue] )", 12, NAVY, weight="700", font=MONO)
s.rect(IX, Y, IW, RH, NAVY); s.t(IX+IW-10, Y+20, "Bonus", 12, "#FFFFFF", "end", "700")
for (y, h), v in zip(ys, val):
    s.rect(IX, y, IW, h, CARD, LIGHT)
    s.t(IX+IW/2 if v is None else IX+IW-10, y+(14 if v is None else 20), "⋮" if v is None else v, 12, FADE if v is None else NAVY, "middle" if v is None else "end")
s.rect(IX, Y, IW, bot-Y, "none", LIGHT)
LX, LW = 250, 380
s.t(LX, Y-14, "LAMBDA( acc, val, acc + val )", 12, NAVY, weight="700", font=MONO)
s.rect(LX, Y, LW, bot-Y, CARD, ORANGE, 6, 1.6)
s.t(LX+20, Y+20, "start:", 12, GREY); s.t(LX+62, Y+20, "acc = 0", 12, ORANGE, weight="700", font=MONO)
xv, xa, xr = LX+128, LX+232, LX+350
last = len(val)-1
for k, ((y, h), v) in enumerate(zip(ys, val)):
    if v is None: s.t(LX+LW/2, y+14, "⋮", 12, FADE, "middle"); continue
    cy = y+RH/2+4; fin = k == last
    s.t(LX+20, cy, "val =", 12, GREY, font=MONO)
    s.t(xv, cy, v, 12, NAVY, "end", "700")
    s.t(xv+12, cy, "+", 12, GREY)
    s.t(xa, cy, acc[k], 12, ORANGE, "end")
    s.t(xa+12, cy, "=", 12, GREY)
    s.t(xr, cy, res[k], 12, ORANGE if fin else FADE, "end", "700")
    if k < 4:
        s.add(f'<path d="M{xr-24} {cy+3} C {xr-50} {cy+11}, {xa+30} {cy+9}, {xa-16} {cy+RH-16}" fill="none" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#ah)"/>')
    arrow(IX+IW+6, LX-6, y+RH/2)
yl, _ = ys[last]
s.rect(xr-72, yl+3, 80, RH-6, "none", ORANGE, 3, 1.6)
s.t(LX+LW, bot+20, "the intermediate steps are not returned", 12, GREY, "end")
# result
RX = 690
arrow(LX+LW+6, RX-6, yl+RH/2, SPILL)
s.t(RX, yl-22, "result: one value", 12, GREY, weight="700")
s.rect(RX, yl-12, 150, 54, CARD, SPILL, 0, 2)
s.t(RX+135, yl+24, "1,957.75", 22, NAVY, "end", "700")
s.t(RX, yl+64, "= SUM( Bonus( … ) ) here", 12, GREY)
# card
NX = 900
s.rect(NX, Y, 240, 226, CARD, LIGHT)
s.t(NX+20, Y+32, "SCAN or REDUCE?", 15, weight="700")
s.t(NX+20, Y+60, "SCAN", 13, NAVY, weight="700", font=MONO); s.t(NX+76, Y+60, "every step → an array", 13, GREY)
s.t(NX+20, Y+86, "REDUCE", 13, ORANGE, weight="700", font=MONO); s.t(NX+76, Y+86, "last step → a scalar", 13, GREY)
s.t(NX+20, Y+112, "array = a table in DAX terms,", 12, GREY)
s.t(NX+20, Y+128, "scalar = a single value.", 12, GREY)
s.t(NX+20, Y+154, "Same LAMBDA( acc, val, … ),", 13, GREY)
s.t(NX+20, Y+174, "only the output differs.", 13, GREY)
s.t(NX+20, Y+204, "Use it when SUM is not enough.", 13, NAVY, weight="700")
# strip: max
SY = 520
s.rect(60, SY, 1080, 118, CARD, LIGHT)
s.t(84, SY+28, "Other rule, other aggregate: the highest revenue", 15, weight="700")
s.t(84, SY+50, "REDUCE( 0, tblData[Revenue], LAMBDA( acc, val, MAX( acc, val ) ) )", 12, NAVY, font=MONO)
vals = ["2,850", "5,700", "880", "4,750", "…"]; CW = 66
s.t(84, SY+78, "values", 12, GREY); s.t(84, SY+102, "acc", 12, GREY, font=MONO)
mx = ["2,850", "5,700", "5,700", "5,700", "…"]
for k in range(5):
    x = 160+k*CW
    s.rect(x, SY+62, CW, 24, CARD, LIGHT); s.t(x+CW-8, SY+78, vals[k], 12, NAVY, "end")
    s.rect(x, SY+86, CW, 24, CARD, LIGHT); s.t(x+CW-8, SY+102, mx[k], 12, FADE, "end")
arrow(160+5*CW+10, 160+5*CW+70, SY+98, SPILL)
s.rect(160+5*CW+80, SY+80, 90, 36, CARD, SPILL, 0, 2); s.t(160+5*CW+160, SY+104, "5,700", 16, NAVY, "end", "700")
s.t(720, SY+88, "Any custom aggregate: a maximum, a", 13, GREY)
s.t(720, SY+106, "concatenation, a weighted average…", 13, GREY)
s.t(60, 668, "REDUCE folds a whole array into one result, step by step.", 18, weight="700")
s.returns("SCALAR VALUE")
s.save(sys.argv[1])
