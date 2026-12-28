import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; NEW = "#F39454"; NEWT = "#FDE9DC"; RED = "#C0392B"; GREEN = "#217346"; LINE = "#D7D8D8"
s = Svg(1200, 680, "Case study: on day 2 a new employee is added; a Text to Columns result is out of date, the formula result updates itself")
s.header("Text processing &amp; iteration", "Excel dynamic array functions", "Case study: a one-off step or one formula", 0,
         "What happens to the staff table when employee #19 is added to the raw list?")
def arrow(x1, x2, y, c=GREY): s.add(f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{c}" stroke-width="1.6" marker-end="url(#ah)"/>')
RH = 14
def raw(x, y, n, new=False):
    s.rect(x, y, 80, RH, NAVY)
    for k in range(n):
        yy = y+RH+k*RH; nw = new and k == n-1
        s.rect(x, yy, 80, RH, NEWT if nw else CARD, LIGHT)
        s.rect(x+6, yy+5, [62, 54, 66, 58, 60, 50, 56][k % 7], 4, NEW if nw else LINE, rx=2)
    s.rect(x, y, 80, RH*(n+1), "none", LIGHT)
def table(x, y, n, new=False, missing=False, outline=SPILL):
    for c in range(3): s.rect(x+c*44, y, 44, RH, NAVY)
    for k in range(n):
        yy = y+RH+k*RH; nw = new and k == n-1
        for c in range(3):
            s.rect(x+c*44, yy, 44, RH, NEWT if nw else CARD, LIGHT)
            s.rect(x+c*44+6, yy+5, [30, 24, 28][(c+k) % 3], 4, NEW if nw else LINE, rx=2)
    h = RH*(n+1)
    if missing:
        s.add(f'<rect x="{x}" y="{y+h}" width="132" height="{RH}" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    s.rect(x, y, 132, h, "none", outline, 0, 1.4)
def badge(x, y, ok, txt):
    s.add(f'<circle cx="{x}" cy="{y}" r="9" fill="{GREEN if ok else RED}"/>')
    s.t(x, y+4, "✓" if ok else "×", 11 if ok else 13, "#FFFFFF", "middle", "700")
    s.t(x+16, y+5, txt, 13, GREEN if ok else RED, weight="700")
D1, D2 = 280, 580
s.t(D1+106, 196, "Day 1: 18 employees", 14, NAVY, "middle", "700")
s.t(D2+106, 196, "Day 2: employee #19 added", 14, ORANGE, "middle", "700")
lanes = [("Text to Columns", ["a one-off operation", "on one snapshot"], False), ("One formula", ["TEXTJOIN + TEXTSPLIT,", "re-runs on every change"], True)]
for i, (name, sub, formula) in enumerate(lanes):
    LY = 212+i*188
    s.rect(60, LY, 820, 176, CARD, LIGHT)
    s.t(84, LY+40, name, 17, weight="700")
    for k, l in enumerate(sub): s.t(84, LY+64+k*20, l, 13, GREY)
    ty = LY+22
    # day 1
    raw(D1, ty, 6); arrow(D1+88, D1+116, ty+50); table(D1+124, ty, 6, outline=SPILL if formula else LIGHT)
    badge(D1+9, ty+RH*8+24, True, "18 rows")
    # day 2
    raw(D2, ty, 7, new=True); arrow(D2+88, D2+116, ty+50)
    if formula:
        table(D2+124, ty, 7, new=True); badge(D2+9, ty+RH*8+24, True, "19 rows, updated by itself")
    else:
        table(D2+124, ty, 6, missing=True, outline=LIGHT); badge(D2+9, ty+RH*8+24, False, "still 18 rows: redo it by hand")
# Part 3 mindset card
PX = 900
s.rect(PX, 212, 240, 364, CARD, LIGHT)
s.t(PX+20, 244, "The same mindset in Part 3", 15, weight="700")
items = [("TEXTSPLIT", "reshapes text"), ("MAP", "a rule per element"), ("SCAN", "a running result"), ("MAKEARRAY", "a grid from positions")]
for k, (f, d) in enumerate(items):
    y = 284+k*56
    s.rect(PX+20, y-16, 200, 44, "#F6F6F6", rx=4)
    s.t(PX+32, y+2, f, 13, NAVY, weight="700", font=MONO); s.t(PX+32, y+20, d, 12, GREY)
s.t(PX+20, 530, "One formula for the whole", 13, GREY)
s.t(PX+20, 550, "column: nothing to drag down.", 13, GREY)
s.t(60, 656, "A one-off step goes out of date; a formula keeps up with the data.", 18, weight="700")
s.save(sys.argv[1])
