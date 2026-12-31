import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; GREEN = "#217346"
CL = {"the list": ("#C9DCE7", SPILL), "the sort key": ("#E3F1E8", GREEN), "per name": ("#FDE9DC", "#C76A2A"), "total of n": ("#E8E0F1", "#7A5BA6")}
s = Svg(1200, 680, "From the outside in: SORTBY( the list, the sort key, -1 ); the list is HSTACK of names and targets; the sort key is MAP over the names; per name is a LAMBDA; the total of n is a SUMPRODUCT")
s.header("Fundamentals", "Excel dynamic array functions", "From the outside in", 0,
         "A helicopter view: each level only names what the level below must deliver, as a black box.")
def chip(x, yb, name):
    fill, col = CL[name]
    w = len(name)*7.2 + 22
    s.rect(x, yb-17, w, 24, fill, col, 12, 1.4)
    s.t(x+w/2, yb, name, 13, col, "middle", "700", style="italic")
    return w
def line(x, yb, parts, size=14, cw=7.7):
    pos = {}
    for kind, v in parts:
        if kind == "c":
            w = chip(x, yb, v); pos[v] = (x, x+w); x += w
        else:
            s.t(x, yb, v, size, NAVY, font=MONO); x += len(v)*cw
    return pos
def down(p1, p2, col):
    (x1, y1), (x2, y2) = p1, p2
    ym = (y1+y2)/2
    s.add(f'<path d="M{x1} {y1} C{x1} {ym} {x2} {ym} {x2} {y2}" fill="none" stroke="{col}" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#ah)"/>')
CX = 190
rows = [(168, 86, "helicopter view"), (270, 104, "zoom in"), (390, 86, "zoom in"), (492, 96, "ground level")]
for y, h, lab in rows:
    s.rect(CX, y, 950, h, CARD, LIGHT)
# altitude rail
RX = 120
s.add(f'<path d="M{RX} {200} V{580}" stroke="{LIGHT}" stroke-width="3"/>')
for i, (y, h, lab) in enumerate(rows):
    s.add(f'<circle cx="{RX}" cy="{y+h/2}" r="7" fill="{ORANGE if i == 0 else CARD}" stroke="{ORANGE}" stroke-width="2"/>')
    s.t(RX, y+h/2+24, lab, 11, GREY, "middle", "700")
# helicopter
hx, hy = RX, 178
s.add(f'<ellipse cx="{hx}" cy="{hy}" rx="14" ry="8" fill="{NAVY}"/>')
s.add(f'<path d="M{hx+12} {hy-1} H{hx+30} M{hx+30} {hy-6} V{hy+4}" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>')
s.add(f'<path d="M{hx-22} {hy-13} H{hx+22} M{hx} {hy-13} V{hy-8}" stroke="{NAVY}" stroke-width="2.2" stroke-linecap="round"/>')
s.add(f'<path d="M{hx-10} {hy+12} H{hx+10} M{hx-6} {hy+8} V{hy+12} M{hx+6} {hy+8} V{hy+12}" stroke="{NAVY}" stroke-width="1.6"/>')
s.add(f'<path d="M{RX-30} 590 H{RX+30}" stroke="{GREY}" stroke-width="2"/>')
for k in range(6): s.add(f'<path d="M{RX-28+k*10} 590 l-6 7" stroke="{GREY}" stroke-width="1.2"/>')
# row 1
y, h, _ = rows[0]
p1 = line(CX+24, y+40, [("t", "= SORTBY( "), ("c", "the list"), ("t", ", "), ("c", "the sort key"), ("t", ", -1 )")], 18, 9.9)
s.t(CX+930-4, y+34, "What do I want?", 13, NAVY, "end", "700")
s.t(CX+930-4, y+54, "The list, sorted by the total tblSales[Revenue] per salesperson, highest first (-1).", 13, GREY, "end")
# row 2
y2, h2, _ = rows[1]
p2a = line(CX+24, y2+36, [("c", "the list"), ("t", " = HSTACK( tblTargets[Salesperson], tblTargets[Target] )")], 12.5, 6.9)
s.t(CX+24, y2+62, "name and target, side by side", 12, GREY)
p2b = line(CX+514, y2+36, [("c", "the sort key"), ("t", " = MAP( tblTargets[Salesperson], "), ("c", "per name"), ("t", " )")], 12.5, 6.9)
s.t(CX+514, y2+62, "sorted on: the total tblSales[Revenue] of each salesperson", 12, GREEN, weight="700")
s.t(CX+24, y2+90, "Two black boxes become two formulas; the list is finished, the sort key still holds a box.", 12, NAVY, weight="700")
# row 3
y3, h3, _ = rows[2]
p3 = line(CX+430, y3+38, [("c", "per name"), ("t", " = LAMBDA( n, "), ("c", "total of n"), ("t", " )")], 14, 7.7)
s.t(CX+430, y3+66, "for each salesperson n in the list", 12, GREY)
# row 4
y4, h4, _ = rows[3]
p4 = line(CX+290, y4+38, [("c", "total of n"), ("t", " = SUMPRODUCT( ( tblSales[Salesperson] = n ) * tblSales[Revenue] )")], 14, 7.7)
s.t(CX+290, y4+66, "add up tblSales[Revenue] where the salesperson is n: this total is the sort key", 12, GREY)
s.t(CX+290, y4+84, "no black box left: the formula is complete", 12, GREEN, weight="700")
# connectors, centre to centre
def mid(p, k): a, b = p[k]; return (a+b)/2
down((mid(p1, "the list"), y+47), (mid(p2a, "the list"), y2+36-21), CL["the list"][1])
down((mid(p1, "the sort key"), y+47), (mid(p2b, "the sort key"), y2+36-21), CL["the sort key"][1])
down((mid(p2b, "per name"), y2+36+11), (mid(p3, "per name"), y3+38-21), CL["per name"][1])
down((mid(p3, "total of n"), y3+38+11), (mid(p4, "total of n"), y4+38-21), CL["total of n"][1])
s.t(60, 650, "Design outside in: name each argument as a black box first, then open one box at a time.", 18, weight="700")
s.save(sys.argv[1])
