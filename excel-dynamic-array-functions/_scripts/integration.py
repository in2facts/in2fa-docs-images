import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; LINE = "#D7D8D8"; HL = "#FDE9DC"; COLT = "#D6E4F2"; TOT = "#EDEDED"
s = Svg(1200, 680, "Integration case: tblData feeds FILTER and SORT, then the Bonus LAMBDA, then GROUPBY and PIVOTBY, each step reading the spill range of the step before")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "Case study: a report that refreshes itself", 0,
         "Four steps, each reading the spill range (#) of the step before: nothing typed, nothing copied.")
def arrow(d, c=GREY): s.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.6" marker-end="url(#ah)"/>')
def mini(x, y, nc, nr, cw=22, rh=11, hi=None, rowhdr=False, tot=False, outline=SPILL):
    for c in range(nc): s.rect(x+c*cw, y, cw, rh, NAVY if not rowhdr else (CARD if c == 0 else COLT), LIGHT)
    for r in range(nr):
        for c in range(nc):
            yy = y+rh+r*rh
            if rowhdr and c == 0: f = HL
            elif tot and (r == nr-1 or c == nc-1): f = TOT
            elif hi is not None and c == hi: f = HL
            else: f = CARD
            s.rect(x+c*cw, yy, cw, rh, f, LIGHT)
            if not (rowhdr and c == 0): s.rect(x+c*cw+5, yy+4, cw-10, 3, ORANGE if (hi is not None and c == hi) else LINE, rx=1.5)
    s.rect(x, y, nc*cw, (nr+1)*rh, "none", outline, 0, 1.4)
def card(x, y, w, h, n, title, sub, part):
    s.rect(x, y, w, h, CARD, LIGHT)
    if n: s.num(x+22, y+24, n, 11)
    s.t(x+(40 if n else 16), y+29, title, 14, NAVY, weight="700")
    s.t(x+16, y+50, sub, 12, GREY)
    if part:
        pw = len(part.replace("&amp;","&"))*6.6+16; s.rect(x+w-pw-10, y+h-28, pw, 20, BLUE, rx=10); s.t(x+w-10-pw/2, y+h-14, part, 11, NAVY, "middle", "700")
def ref(x, y, txt, sub):
    s.t(x, y, txt, 14, SPILL, weight="700", font=MONO); s.t(x+len(txt)*8.2+8, y, sub, 12, GREY)
CY, CH = 214, 290
# source
card(60, CY, 160, CH, None, "tblData", "raw transactions", "")
mini(80, CY+70, 3, 12, cw=38, rh=12, outline=LIGHT)
s.t(80, CY+250, "30 rows", 12, GREY)
# step 1
card(250, CY, 200, CH, "1", "FILTER + SORT", "Revenue ≥ €800, descending", "Parts 1 &amp; 2")
mini(270, CY+70, 3, 8, cw=50, rh=12)
ref(270, CY+200, "B5#", "20 rows")
# step 2
card(480, CY, 220, CH, "2", "Bonus LAMBDA + HSTACK", "adds a 4th column: Bonus", "Parts 2 &amp; 4")
mini(500, CY+70, 4, 8, cw=44, rh=12, hi=3)
ref(500, CY+200, "B29#", "20 rows × 4")
arrow(f"M{226} {CY+120} H{244}"); arrow(f"M{456} {CY+120} H{474}")
# step 3 and 4
card(760, CY, 380, 130, "3", "GROUPBY: region report", "revenue and bonus per region", "Part 4")
mini(776, CY+64, 3, 4, cw=46, rh=11)
card(760, CY+150, 380, 140, "4", "PIVOTBY: region × product", "revenue per region and product", "Part 4")
mini(776, CY+214, 7, 5, cw=30, rh=11, rowhdr=True, tot=True)
arrow(f"M{706} {CY+120} C {730} {CY+120}, {730} {CY+65}, {754} {CY+65}", SPILL)
arrow(f"M{706} {CY+120} C {730} {CY+120}, {730} {CY+220}, {754} {CY+220}", SPILL)
s.t(708, CY+112, "#", 13, SPILL, weight="700", font=MONO)
s.t(230, CY+112, "", 1)
# band
s.rect(60, 532, 1080, 50, HL)
s.t(84, 556, "Add or edit a transaction in tblData: all four steps recalculate, in order, with no manual refresh.", 14, NAVY, weight="700")
s.t(84, 574, "Every step reads the # spill range of the step before it.", 12, GREY)
s.t(60, 650, "One dynamic, self-refreshing report, built from the functions of all four parts.", 18, weight="700")
s.save(sys.argv[1])
