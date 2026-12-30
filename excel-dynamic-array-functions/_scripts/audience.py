import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
s = Svg(1200, 680, "Who is this for: not beginners; advanced Excel users who know VLOOKUP or XLOOKUP, SUMPRODUCT and PivotTables, ready to take the step to dynamic array functions; analysts, controllers, reporting specialists and other professionals")
s.header("Introduction", "Excel dynamic array functions", "Who is this for?", 0,
         "Advanced Excel users who know the classic functions, and are ready for the next step.")
def chip(x, y, txt, fill=CARD, stroke=LIGHT, color=NAVY):
    w = len(txt)*7.4 + 18
    s.rect(x, y, w, 24, fill, stroke, 12, 1)
    s.t(x+w/2, y+16, txt, 12, color, "middle", "700", font=MONO)
    return w + 8
BASE = 436
# ---------- step 1: beginner ----------
X1, W1, T1 = 60, 320, 392
s.rect(X1, T1, W1, BASE-T1, "#E3E3E3", None, 4)
s.t(X1+20, T1+29, "formula basics", 14, GREY, weight="700")
s.t(X1+20, T1-96, "Beginner", 20, FADE, weight="700")
s.rect(X1+120, T1-112, 96, 22, CARD, FADE, 11, 1); s.t(X1+168, T1-97, "not targeted", 11, GREY, "middle", "700")
s.t(X1+20, T1-70, "a working knowledge of Excel", 13, GREY)
s.t(X1+20, T1-52, "formulas and formula logic", 13, GREY)
s.t(X1+20, T1-34, "is assumed", 13, GREY)
# ---------- step 2: advanced user ----------
X2, W2, T2 = 400, 360, 346
s.rect(X2, T2, W2, BASE-T2, NAVY, None, 4)
s.t(X2+20, T2+30, "advanced", 14, "#FFFFFF", weight="700")
s.t(X2+20, T2+50, "formulas, PivotTables and", 12, "#C9CACA")
s.t(X2+20, T2+66, "large datasets, every day", 12, "#C9CACA")
s.t(X2+20, T2-100, "Advanced Excel user", 20, weight="700")
s.rect(X2+230, T2-116, 104, 24, ORANGE, None, 12); s.t(X2+282, T2-99, "you are here", 12, NAVY, "middle", "700")
s.t(X2+20, T2-74, "comfortable with the classics:", 13, GREY)
x = X2+20
for c in ["VLOOKUP / XLOOKUP", "SUMPRODUCT"]: x += chip(x, T2-60, c)
chip(X2+20, T2-30, "PivotTables")
# ---------- step 3: dynamic arrays ----------
X3, W3, T3 = 780, 360, 300
s.rect(X3, T3, W3, BASE-T3, SPILL, None, 4)
s.t(X3+20, T3+30, "dynamic arrays", 14, "#FFFFFF", weight="700")
s.t(X3+20, T3+50, "this training", 12, "#E1ECF6")
# spill motif inside the block
s.t(X3+20, T3+76, "one formula that spills,", 12, "#FFFFFF")
s.t(X3+20, T3+92, "no helper columns", 12, "#FFFFFF")
s.t(X3+20, T3-74, "Dynamic array functions", 20, weight="700")
s.t(X3+20, T3-50, "the new generation:", 13, GREY)
x = X3+20
for c in ["FILTER", "LET", "LAMBDA", "GROUPBY"]: x += chip(x, T3-36, c, "#E1ECF6", SPILL, NAVY)
# step arrow
s.add(f'<path d="M{X2+W2-60} {T2-8} C{X2+W2-10} {T2-30} {X3-40} {T3+40} {X3-6} {T3+40}" fill="none" stroke="{ORANGE}" stroke-width="2" marker-end="url(#ah)"/>')
s.t(X2+W2-70, T2-12, "ready to take the step", 12, ORANGE, "end", "700")
# ---------- roles ----------
SY = 452
s.rect(60, SY, 1080, 144, CARD, LIGHT)
s.t(84, SY+32, "Typical participants", 16, weight="700")
s.t(84, SY+52, "professionals who work daily with formulas, PivotTables and large datasets", 13, GREY)
def ic_analyst(x, y):
    for k, h in enumerate([14, 24, 18, 30]): s.rect(x+4+k*9, y+34-h, 6, h, SPILL if k == 3 else BLUE)
    s.rect(x, y+35, 42, 1.6, NAVY)
def ic_controller(x, y):
    s.rect(x+4, y, 32, 36, CARD, NAVY, 2, 1.6)
    for k in range(3): s.rect(x+10, y+8+k*8, 12, 2.5, GREY)
    s.add(f'<path d="M{x+24} {y+24} l4 4 l8 -10" fill="none" stroke="{ORANGE}" stroke-width="2.4"/>')
def ic_report(x, y):
    s.rect(x+4, y, 32, 36, CARD, NAVY, 2, 1.6)
    s.add(f'<path d="M{x+9} {y+28} L{x+16} {y+20} L{x+22} {y+24} L{x+31} {y+11}" fill="none" stroke="{SPILL}" stroke-width="2"/>')
    s.rect(x+9, y+6, 14, 2.5, ORANGE)
def ic_person(x, y):
    s.add(f'<circle cx="{x+20}" cy="{y+10}" r="8" fill="none" stroke="{NAVY}" stroke-width="1.8"/>')
    s.add(f'<path d="M{x+6} {y+36} C{x+6} {y+22} {x+34} {y+22} {x+34} {y+36}" fill="none" stroke="{NAVY}" stroke-width="1.8"/>')
roles = [(ic_analyst, "Analysts", "turn data into insight"),
         (ic_controller, "Controllers", "close, check and explain the numbers"),
         (ic_report, "Reporting specialists", "build recurring reports"),
         (ic_person, "Other professionals", "who live in Excel every day")]
for i, (ic, t1, t2) in enumerate(roles):
    x = 84 + i*262
    s.rect(x-8, SY+72, 250, 56, "#FAFAFA", None, 4)
    ic(x, SY+81)
    s.t(x+54, SY+96, t1, 14, NAVY, weight="700")
    s.t(x+54, SY+114, t2, 12, GREY)
s.t(60, 650, "You know the classics; this training takes you to the new generation of functions.", 18, weight="700")
s.save(sys.argv[1])
