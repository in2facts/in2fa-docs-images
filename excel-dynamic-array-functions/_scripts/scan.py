import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"
s = Svg(1200, 680, "SCAN carries an accumulator from row to row: 0 + 2,850, then 2,850 + 1,100, and returns every step")
s.header("Text processing &amp; iteration", "Excel dynamic array functions", "SCAN: a running result, step by step", 0,
         "SCAN works like MAP, but each result is carried over to the next element as the accumulator.")
s.chip(60, 160, "= SCAN( 0, tblSales[Revenue], LAMBDA( acc, val, acc + val ) )")
def arrow(x1, x2, y, c=GREY): s.add(f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{c}" stroke-width="1.4" marker-end="url(#ah)"/>')
rev = ["2,850", "1,100", "500", "720", "1,900"]; tot = ["2,850", "3,950", "4,450", "5,170", "7,070"]
acc = ["0"] + tot[:-1]
Y, RH = 246, 30
def column(x, w, head, vals, outline=None, bold=False):
    s.rect(x, Y, w, RH, NAVY); s.t(x+w-10, Y+20, head, 12, "#FFFFFF", "end", "700")
    for k, v in enumerate(vals + [None]):
        h = 20 if v is None else RH; y = Y+RH+k*RH
        s.rect(x, y, w, h, CARD, LIGHT)
        s.t(x+w/2 if v is None else x+w-10, y+(14 if v is None else 20), "⋮" if v is None else v, 12, FADE if v is None else NAVY, "middle" if v is None else "end", "700" if bold and v else "400")
    bot = Y+RH+len(vals)*RH+20
    s.rect(x, Y, w, bot-Y, "none", outline or LIGHT, 0, 1.6 if outline else 1)
    return bot
IX, IW = 60, 130
s.t(IX, Y-14, "tblSales[Revenue]", 12, NAVY, weight="700", font=MONO)
bot = column(IX, IW, "Revenue", rev)
# lambda box
LX, LW = 270, 330
s.t(LX, Y-14, "LAMBDA( acc, val, acc + val )", 12, NAVY, weight="700", font=MONO)
s.rect(LX, Y, LW, bot-Y, CARD, ORANGE, 6, 1.6)
s.t(LX+20, Y+20, "start:", 12, GREY); s.t(LX+62, Y+20, "acc = 0", 12, ORANGE, weight="700", font=MONO)
s.t(LX+80, Y+20, "", 1)
for cx_, lab in ((LX+80, "acc"), (LX+170, "val"), (LX+270, "new acc")): s.t(cx_, Y+RH-4+0, "", 1)
xv, xa, xr = LX+118, LX+200, LX+300
for k in range(5):
    y = Y+RH+k*RH+RH/2
    s.t(LX+20, y+4, "val =", 12, GREY, font=MONO)
    s.t(xv, y+4, rev[k], 12, NAVY, "end", "700")
    s.t(xv+12, y+4, "+", 12, GREY)
    s.t(xa, y+4, acc[k], 12, ORANGE, "end")
    s.t(xa+12, y+4, "=", 12, GREY)
    s.t(xr, y+4, tot[k], 12, ORANGE, "end", "700")
    if k < 4:
        s.add(f'<path d="M{xr-20} {y+7} C {xr-40} {y+15}, {xa+20} {y+13}, {xa-12} {y+RH-12}" fill="none" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#ah)"/>')
    arrow(IX+IW+6, LX-6, y); arrow(LX+LW+6, 690-6, y, SPILL)
s.t(LX+LW/2, Y+RH+5*RH+14, "⋮", 12, FADE, "middle")
# hide placeholder header pieces: column captions inside box
s.t(xa, Y+RH-2, "", 1)
RX, RW = 690, 160
s.t(RX, Y-14, "spilled result", 12, GREY, weight="700")
column(RX, RW, "Running total", tot, SPILL, True)
s.t(LX+LW-12, bot+22, "↻ each result becomes the next acc", 12, ORANGE, "end", "700")
# card: MAP vs SCAN
NX = 900
s.rect(NX, Y, 240, 196, CARD, LIGHT)
s.t(NX+20, Y+32, "MAP or SCAN?", 15, weight="700")
s.t(NX+20, Y+58, "MAP", 13, NAVY, weight="700", font=MONO); s.t(NX+60, Y+58, "each result stands alone", 13, GREY)
s.t(NX+20, Y+84, "SCAN", 13, ORANGE, weight="700", font=MONO); s.t(NX+60, Y+84, "each result feeds the next", 13, GREY)
s.t(NX+20, Y+120, "Both return one result", 13, GREY)
s.t(NX+20, Y+140, "per element, in one formula:", 13, GREY)
s.t(NX+20, Y+160, "nothing to copy down.", 13, GREY)
# strip: running maximum
SY = 490
s.rect(60, SY, 1080, 130, CARD, LIGHT)
s.t(84, SY+30, "Same pattern, other rule: a running maximum", 15, weight="700")
s.t(84, SY+54, "SCAN( 0, values, LAMBDA( acc, val, MAX( acc, val ) ) )", 12, NAVY, font=MONO)
vals = ["500", "1,100", "720", "2,850", "1,900"]; mx = ["500", "1,100", "1,100", "2,850", "2,850"]
CW = 70
s.t(84, SY+84, "values", 12, GREY); s.t(84, SY+108, "running max", 12, GREY)
for k in range(5):
    x = 180+k*CW
    s.rect(x, SY+68, CW, 24, CARD, LIGHT); s.t(x+CW-8, SY+84, vals[k], 12, NAVY, "end")
    s.rect(x, SY+92, CW, 24, CARD, LIGHT); s.t(x+CW-8, SY+108, mx[k], 12, ORANGE, "end", "700")
s.rect(180, SY+92, 5*CW, 24, "none", SPILL, 0, 1.4)
s.t(560, SY+100, "The LAMBDA decides what is carried over: a sum, a maximum, a count…", 13, GREY)
s.t(60, 656, "SCAN = MAP with a memory: every step sees the result of the step before.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
