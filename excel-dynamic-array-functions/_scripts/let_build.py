import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; GREEN = "#217346"; FADE = "#A9AAAA"
NB, NC = ("#C9DCE7", SPILL)
RB, RC = ("#E3F1E8", GREEN)
s = Svg(1200, 680, "Building Assignment 11 step by step: 1 HSTACK the three output columns, 2 SORTBY revenue descending, 3 determine the global parameters names and rev with LET")
s.header("Fundamentals", "Excel dynamic array functions", "Assignment 11, step by step", 0,
         "Start from the output you want, sort it, then turn what repeats into global parameters with LET.")
def box(x, yb, name, fill, col, mono=False):
    w = len(name)*(7.7 if mono else 7.2) + 22
    s.rect(x, yb-16, w, 22, fill, col, 11, 1.4)
    s.t(x+w/2, yb, name, 13, col, "middle", "700", font=MONO if mono else None, style="normal" if mono else "italic")
    return w
def tag(x, yb, name, fill, col):
    w = len(name)*7.7 + 30
    s.add(f'<path d="M{x} {yb-5} L{x+12} {yb-16} H{x+w} V{yb+6} H{x+12} Z" fill="{fill}" stroke="{col}" stroke-width="1.5" stroke-linejoin="round"/>')
    s.add(f'<circle cx="{x+10}" cy="{yb-5}" r="2.3" fill="#FFFFFF" stroke="{col}" stroke-width="1.1"/>')
    s.t(x+12+(w-12)/2, yb, name, 13, col, "middle", "700", font=MONO)
    return w
def line(x, yb, parts, size=13, cw=7.15):
    for kind, v in parts:
        if kind == "t":
            s.t(x, yb, v, size, NAVY, font=MONO); x += len(v)*cw
        elif kind == "rev?":
            x += box(x, yb, "revenue", RB, RC)
        elif kind == "names":
            x += tag(x, yb, "names", NB, NC)
        elif kind == "rev":
            x += tag(x, yb, "rev", RB, RC)
    return x
def mini(x, y, rows, sorted_=False):
    ws = [78, 66, 70]
    heads = ["Salesperson", "Target", "Revenue"]
    fills = [NB, CARD, RB]
    xx = x
    for k, (h, w) in enumerate(zip(heads, ws)):
        s.rect(xx, y, w, 20, NAVY, "#C4C5C5", 0, 0.8)
        s.t(xx+(6 if k == 0 else w-6), y+14, h, 11, "#FFFFFF", "start" if k == 0 else "end", "700")
        for r, row in enumerate(rows):
            s.rect(xx, y+20+r*18, w, 18, fills[k] if row[k] != "…" else CARD, "#C4C5C5", 0, 0.8)
            s.t(xx+(6 if k == 0 else w-6), y+33+r*18, row[k], 11, NAVY if row[k] != "…" else FADE, "start" if k == 0 else "end")
        xx += w
    s.rect(x, y+20, sum(ws), 18*len(rows), "none", SPILL, 0, 1.6)
CX = 170
def step(y, h, n, title, sub):
    s.rect(CX, y, 1140-CX, h, CARD, LIGHT)
    s.num(CX+26, y+28, n, 12)
    s.t(CX+48, y+34, title, 17, weight="700")
    s.t(CX+48+len(title)*7.9+14, y+34, sub, 13, GREY)
X = CX+24
# ---------- 1 HSTACK ----------
Y1, H1 = 166, 108
step(Y1, H1, 1, "Start with the output", "the three columns you want")
line(X, Y1+66, [("t", "= HSTACK( tblTargets[Salesperson], tblTargets[Target], "), ("rev?", ""), ("t", " )")])
s.t(X, Y1+92, "Salesperson and Target exist in tblTargets; the revenue is still a black box.", 12, GREY)
mini(912, Y1+12, [("Anke", "12,000", "7,725"), ("Bram", "8,000", "5,675"), ("Carla", "9,500", "8,460"), ("…", "…", "…")])
# ---------- 2 SORTBY ----------
Y2, H2 = 286, 108
step(Y2, H2, 2, "Sort it by revenue, highest first", "wrap the output in SORTBY")
line(X, Y2+66, [("t", "= SORTBY( HSTACK( tblTargets[Salesperson], tblTargets[Target], "), ("rev?", ""), ("t", " ), "), ("rev?", ""), ("t", ", -1 )")], 12.5, 6.9)
s.t(X, Y2+92, "The revenue is now needed twice: as the third column and as the sort key.", 12, GREEN, weight="700")
mini(912, Y2+12, [("Els", "15,000", "10,010"), ("Carla", "9,500", "8,460"), ("Anke", "12,000", "7,725"), ("…", "…", "…")])
# ---------- 3 LET ----------
Y3, H3 = 406, 204
step(Y3, H3, 3, "Determine the global parameters", "name what is needed more than once, with LET")
L3 = dict(size=12, cw=6.6)
line(X, Y3+66, [("t", "= LET( "), ("names", ""), ("t", ", tblTargets[Salesperson],")], **L3)
line(X, Y3+96, [("t", "       "), ("rev", ""), ("t", ", MAP( "), ("names", ""), ("t", ", LAMBDA( n, SUMPRODUCT( ( tblSales[Salesperson] = n ) * tblSales[Revenue] ) ) ),")], **L3)
line(X, Y3+126, [("t", "       SORTBY( HSTACK( "), ("names", ""), ("t", ", tblTargets[Target], "), ("rev", ""), ("t", " ), "), ("rev", ""), ("t", ", -1 ) )")], **L3)
notes = [(NC, "names: the salesperson column", "used by HSTACK and by MAP"),
         (RC, "rev: revenue per salesperson", "calculated once, used twice"),
         (NAVY, "the calculation: steps 1 and 2", "the black box replaced by rev")]
for i, (col, a, b) in enumerate(notes):
    nx = X + i*305
    s.rect(nx, Y3+146, 290, 44, "#FAFAFA", None, 4)
    s.rect(nx, Y3+146, 4, 44, col)
    s.t(nx+14, Y3+164, a, 12, col, weight="700")
    s.t(nx+14, Y3+181, b, 11, GREY)
# altitude rail
RX = 105
s.add(f'<path d="M{RX} 206 V{Y3+H3-10}" stroke="{LIGHT}" stroke-width="3"/>')
for i, (y, h, lab) in enumerate([(Y1, H1, "helicopter view"), (Y2, H2, "zoom in"), (Y3, H3, "ground level")]):
    cy = y+h/2 if i < 2 else y+60
    s.add(f'<circle cx="{RX}" cy="{cy}" r="7" fill="{ORANGE if i == 0 else CARD}" stroke="{ORANGE}" stroke-width="2"/>')
    s.t(RX, cy+24, lab, 11, GREY, "middle", "700")
hx, hy = RX, 182
s.add(f'<ellipse cx="{hx}" cy="{hy}" rx="14" ry="8" fill="{NAVY}"/>')
s.add(f'<path d="M{hx+12} {hy-1} H{hx+30} M{hx+30} {hy-6} V{hy+4}" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>')
s.add(f'<path d="M{hx-22} {hy-13} H{hx+22} M{hx} {hy-13} V{hy-8}" stroke="{NAVY}" stroke-width="2.2" stroke-linecap="round"/>')
s.add(f'<path d="M{hx-10} {hy+12} H{hx+10} M{hx-6} {hy+8} V{hy+12} M{hx+6} {hy+8} V{hy+12}" stroke="{NAVY}" stroke-width="1.6"/>')
gy = Y3+H3
s.add(f'<path d="M{RX-30} {gy} H{RX+30}" stroke="{GREY}" stroke-width="2"/>')
for k in range(6): s.add(f'<path d="M{RX-28+k*10} {gy} l-6 7" stroke="{GREY}" stroke-width="1.2"/>')
s.t(60, 650, "Output first, then the sort, then the global parameters: the formula builds itself.", 18, weight="700")
s.save(sys.argv[1])
