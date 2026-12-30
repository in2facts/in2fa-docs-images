import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; GREEN = "#217346"
LETC, LAMC = SPILL, ORANGE
LETBG, LAMBG = "#E1ECF6", HL
s = Svg(1200, 680, "LET versus LAMBDA: LET names values inside one formula, calculated once; LAMBDA names parameters so the same calculation can be reused with different inputs; a LAMBDA often uses LET inside")
s.header("Fundamentals", "Excel dynamic array functions", "LET versus LAMBDA", 0,
         "Both work with names, but LET names values and LAMBDA names parameters.")
CW = 7.7
def code(x, y, parts, size=14):
    """parts: list of (text, kind) with kind None, 'let' or 'lam'"""
    for txt, k in parts:
        w = len(txt)*CW
        if k:
            s.rect(x-1, y-14, w+2, 19, LETBG if k == "let" else LAMBG, LETC if k == "let" else LAMC, 3, 1)
        s.t(x, y, txt, size, NAVY if not k else (LETC if k == "let" else "#B5601F"), weight="700" if k else "400", font=MONO)
        x += w
    return x
def card(x0, y0, w, h, word, col, title, sub):
    s.rect(x0, y0, w, h, CARD, LIGHT)
    s.rect(x0, y0, w, 5, col)
    s.t(x0+24, y0+40, word, 20, col, weight="700", font=MONO)
    tx = x0+24+len(word)*11+14
    s.t(tx, y0+40, title, 18, weight="700")
    s.t(x0+24, y0+62, sub, 13, GREY)
def facts(x0, y0, w, rows):
    for i, (lab, val) in enumerate(rows):
        y = y0 + i*30
        if i % 2 == 0: s.rect(x0+20, y-20, w-40, 28, "#FAFAFA")
        s.t(x0+32, y, lab, 12, GREY, weight="700")
        s.t(x0+130, y, val, 14)
Y, H, W = 172, 330, 530
L, R = 60, 610
# ---------- LET ----------
card(L, Y, W, H, "LET", LETC, "names values", "inside one formula, calculated once")
s.rect(L+20, Y+80, W-40, 98, "#F6F6F6", None, 4)
code(L+34, Y+106, [("= LET( ", None), ("rev", "let"), (", tblSales[Revenue],", None)])
code(L+34, Y+132, [("       ", None), ("avg", "let"), (", AVERAGE( ", None), ("rev", "let"), (" ),", None)])
code(L+34, Y+158, [("       FILTER( tblSales, ", None), ("rev", "let"), (" > ", None), ("avg", "let"), (" ) )", None)])
s.t(L+W-34, Y+106, "rev = the column", 12, GREY, "end")
s.t(L+W-34, Y+132, "avg builds on rev", 12, GREY, "end")
s.t(L+W-34, Y+158, "last = the result", 12, GREY, "end")
facts(L, Y+214, W, [("Names", "values and intermediate results"),
                    ("Calculated", "once, then reused inside the formula"),
                    ("Scope", "only this one formula, not in Name Manager"),
                    ("Inputs", "fixed: written into the formula")])
# ---------- LAMBDA ----------
card(R, Y, W, H, "LAMBDA", LAMC, "names parameters", "a reusable calculation")
s.rect(R+20, Y+80, W-40, 98, "#F6F6F6", None, 4)
code(R+34, Y+106, [("Bonus = LAMBDA( ", None), ("revenue", "lam"), (", ", None), ("revenue", "lam"), (" * 0.05 )", None)])
code(R+34, Y+132, [("= Bonus( ", None), ("12000", "lam"), (" )", None)])
s.t(R+34+19*CW, Y+132, "→ 600", 14, GREEN, weight="700")
code(R+34, Y+158, [("= Bonus( ", None), ("8460", "lam"), (" )", None)])
s.t(R+34+19*CW, Y+158, "→ 423", 14, GREEN, weight="700")
s.t(R+W-34, Y+106, "in Name Manager", 12, GREY, "end")
s.t(R+W-34, Y+132, "called in any cell,", 12, GREY, "end")
s.t(R+W-34, Y+158, "with new inputs", 12, GREY, "end")
facts(R, Y+214, W, [("Names", "parameters: placeholders for the inputs"),
                    ("Calculated", "each time it is called"),
                    ("Scope", "the whole workbook, once named"),
                    ("Inputs", "supplied at the call: Bonus( 12000 )")])
# ---------- metaphor icons ----------
# LET: a tag tied to a set of values
cx, cy = L+330, Y+16
for i in range(3):
    s.rect(cx, cy+i*15, 46, 15, LETBG if i == 0 else CARD, LETC, 0, 1.2)
s.add(f'<path d="M{cx+46} {cy+22} C{cx+62} {cy+22} {cx+64} {cy+34} {cx+80} {cy+34}" fill="none" stroke="{GREY}" stroke-width="1.4"/>')
tx, ty = cx+80, cy+22
s.add(f'<path d="M{tx} {ty+12} L{tx+12} {ty} H{tx+64} V{ty+24} H{tx+12} Z" fill="{LETBG}" stroke="{LETC}" stroke-width="1.6" stroke-linejoin="round"/>')
s.add(f'<circle cx="{tx+10}" cy="{ty+12}" r="2.5" fill="{CARD}" stroke="{LETC}" stroke-width="1.2"/>')
s.t(tx+40, ty+17, "rev", 14, LETC, "middle", "700", font=MONO)
s.t(cx+23, Y+80-6, "a tag on the values", 11, GREY, "start")
# LAMBDA: a box that receives the input at each call
bx, by = R+430, Y+24
s.add(f'<path d="M{bx} {by} l-10 -10 M{bx+80} {by} l10 -10" stroke="{LAMC}" stroke-width="1.6" stroke-linecap="round"/>')
s.rect(bx, by, 80, 32, LAMBG, LAMC, 2, 1.6)
s.t(bx+40, by+21, "revenue", 13, "#B5601F", "middle", "700", font=MONO)
for i, v in enumerate(["12000", "8460"]):
    vx, vy = R+330, Y+14+i*25
    s.rect(vx, vy, 52, 20, CARD, LAMC, 10, 1.2)
    s.t(vx+26, vy+14, v, 12, NAVY, "middle", font=MONO)
    s.add(f'<path d="M{vx+56} {vy+10} H{bx-6}" fill="none" stroke="{GREY}" stroke-width="1.4" marker-end="url(#ah)"/>' if i == 0 else
          f'<path d="M{vx+56} {vy+10} H{bx-30} V{by+24} H{bx-6}" fill="none" stroke="{GREY}" stroke-width="1.4" stroke-dasharray="3 3" marker-end="url(#ah)"/>')
s.t(R+330, Y+80-6, "an empty box, filled at each call", 11, GREY)
# ---------- together ----------
TY = 516
s.rect(60, TY, 1080, 88, CARD, LIGHT)
s.t(84, TY+32, "Together", 17, weight="700")
s.t(168, TY+32, "a LAMBDA often uses LET inside, to name an intermediate result once", 13, GREY)
s.rect(850, TY+18, 14, 14, LAMBG, LAMC, 3); s.t(870, TY+30, "LAMBDA parameter", 12, GREY)
s.rect(1000, TY+18, 14, 14, LETBG, LETC, 3); s.t(1020, TY+30, "LET name", 12, GREY)
x = code(84, TY+66, [("Shortfall = LAMBDA( ", None), ("revenue", "lam"), (", ", None), ("target", "lam"), (", LET( ", None),
                     ("gap", "let"), (", ", None), ("target", "lam"), (" - ", None), ("revenue", "lam"), (", IF( ", None),
                     ("gap", "let"), (" > 0, ", None), ("gap", "let"), (", 0 ) ) )", None)])
code(x+34, TY+66, [("= Shortfall( 7725, 12000 )", None)])
s.t(x+34+26*CW+10, TY+66, "→ 4,275", 14, GREEN, weight="700")
s.t(60, 650, "LET: name a value once inside a formula. LAMBDA: name the inputs, and reuse the formula everywhere.", 18, weight="700")
s.save(sys.argv[1])
