import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; GREEN = "#217346"
LETC, LAMC, LAMT = SPILL, ORANGE, "#B5601F"
LETBG, LAMBG = "#E1ECF6", HL
s = Svg(1200, 680, "LAMBDA with LET inside: Shortfall = LAMBDA( revenue, target, LET( gap, target - revenue, IF( gap > 0, gap, 0 ) ) ), traced for two calls")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "LAMBDA with LET inside", 0,
         "Shortfall: how far revenue stays below target, as one reusable function.")
def code(x, y, parts, size=14, cw=7.7):
    for txt, k in parts:
        w = len(txt)*cw
        if k:
            s.rect(x-1, y-14, w+2, 19, LETBG if k == "let" else LAMBG, LETC if k == "let" else LAMC, 3, 1)
        s.t(x, y, txt, size, NAVY if not k else (LETC if k == "let" else LAMT), weight="700" if k else "400", font=MONO)
        x += w
    return x
def tag(x, y, txt, w=56):
    s.add(f'<path d="M{x} {y+12} L{x+12} {y} H{x+w} V{y+24} H{x+12} Z" fill="{LETBG}" stroke="{LETC}" stroke-width="1.6" stroke-linejoin="round"/>')
    s.add(f'<circle cx="{x+10}" cy="{y+12}" r="2.5" fill="{CARD}" stroke="{LETC}" stroke-width="1.2"/>')
    s.t(x+12+(w-12)/2, y+17, txt, 13, LETC, "middle", "700", font=MONO)
def box(x, y, name, val, w=96):
    s.add(f'<path d="M{x} {y} l-8 -8 M{x+w} {y} l8 -8" stroke="{LAMC}" stroke-width="1.6" stroke-linecap="round"/>')
    s.rect(x, y, w, 40, LAMBG, LAMC, 2, 1.6)
    s.t(x+w/2, y+15, name, 11, LAMT, "middle", "700", font=MONO)
    s.t(x+w/2, y+33, val, 15, NAVY, "middle", "700", font=MONO)
def down(x, y1, y2):
    s.add(f'<path d="M{x} {y1} V{y2}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
Y, H = 172, 424
# ---------- left: anatomy ----------
L, W = 60, 530
s.rect(L, Y, W, H, CARD, LIGHT)
s.t(L+24, Y+36, "The formula, layer by layer", 17, weight="700")
s.rect(L+20, Y+56, W-40, 296, "#FFF8F3", LAMC, 4, 1.4)
s.rect(L+20, Y+56, 150, 22, LAMC, None, 4); s.t(L+30, Y+72, "LAMBDA: the boxes", 12, "#FFFFFF", weight="700")
code(L+40, Y+108, [("Shortfall = LAMBDA( ", None), ("revenue", "lam"), (", ", None), ("target", "lam"), (",", None)])
s.num(L+44, Y+134, 1, 10); s.t(L+60, Y+139, "empty boxes, filled with new inputs at each call", 12, GREY)
s.rect(L+44, Y+160, W-88, 156, "#F2F7FC", LETC, 4, 1.4)
s.rect(L+44, Y+160, 110, 22, LETC, None, 4); s.t(L+54, Y+176, "LET: the tag", 12, "#FFFFFF", weight="700")
code(L+62, Y+212, [("LET( ", None), ("gap", "let"), (", ", None), ("target", "lam"), (" - ", None), ("revenue", "lam"), (",", None)])
s.num(L+66, Y+238, 2, 10); s.t(L+82, Y+243, "gap is calculated once from the boxes", 12, GREY)
code(L+62, Y+276, [("     IF( ", None), ("gap", "let"), (" > 0, ", None), ("gap", "let"), (", 0 ) )", None)])
s.num(L+66, Y+300, 3, 10); s.t(L+82, Y+305, "the result: gap is tested, then returned", 12, GREY)
code(L+40, Y+340, [(")", None)])
s.t(L+24, Y+384, "Defined once in the Name Manager as Shortfall,", 13, NAVY)
s.t(L+24, Y+404, "then called in any cell like a built-in function.", 13, NAVY)
# ---------- right: two calls ----------
R = 610
s.rect(R, Y, W, H, CARD, LIGHT)
s.t(R+24, Y+36, "Two calls, traced", 17, weight="700")
calls = [("= Shortfall( 7725, 12000 )", "Anke: below target", "7,725", "12,000", "12000 - 7725", "4275", "IF( 4275 > 0, 4275, 0 )", "4,275", "4,275 short of target"),
         ("= Shortfall( 8500, 8000 )", "above target", "8,500", "8,000", "8000 - 8500", "-500", "IF( -500 > 0, -500, 0 )", "0", "no shortfall")]
for i, (call, sub, rv, tg, expr, g, iff, res, note) in enumerate(calls):
    cx = R + 20 + i*250; mid = cx + 115
    s.rect(cx, Y+54, 230, 28, "#F6F6F6", None, 4)
    s.t(mid, Y+73, call, 13, NAVY, "middle", "700", font=MONO)
    s.t(mid, Y+100, sub, 12, GREY, "middle")
    box(cx+18, Y+122, "revenue", rv, 88); box(cx+124, Y+122, "target", tg, 88)
    down(mid, Y+168, Y+188)
    tag(cx+8, Y+196, "gap", 60)
    s.t(cx+76, Y+213, "= " + expr, 13, NAVY, font=MONO)
    s.t(cx+76, Y+236, "= " + g, 13, LETC, weight="700", font=MONO)
    down(mid, Y+248, Y+268)
    s.t(mid, Y+290, iff, 13, NAVY, "middle", font=MONO)
    down(mid, Y+302, Y+322)
    s.rect(mid-50, Y+330, 100, 34, GREEN if res != "0" else GREY, None, 17)
    s.t(mid, Y+353, res, 17, "#FFFFFF", "middle", "700", font=MONO)
    s.t(mid, Y+388, note, 12, GREY, "middle")
s.add(f'<path d="M{R+265} {Y+60} V{Y+H-20}" stroke="{LIGHT}" stroke-width="1" stroke-dasharray="4 4"/>')
s.t(60, 650, "LAMBDA supplies the inputs, LET names the gap once, and IF decides the result.", 18, weight="700")
s.save(sys.argv[1])
