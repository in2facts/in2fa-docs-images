import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 680, "Stage B: every spill anchor gets a name in the Name Manager, and every chart series reads a name instead of a cell, so the helper columns can be deleted")
s.header("Labs", "Excel dynamic array functions", "Stage B: a name in front of every array", 0,
         "The chart reads names, never cells; at this stage each name simply points at a spill anchor.")
Y0, RS, BH = 232, 40, 32
cols = [(60, 300, "Sheet: spill anchors"), (400, 410, "Name Manager"), (870, 270, "Chart series")]
for x, w, t in cols:
    s.rect(x, 166, w, 354, CARD, LIGHT); s.t(x+16, 194, t, 15, weight="700")
anchors = [("B5#", "summary, 5 × 5"), ("B20#", "KPI names"), ("B32#", "Average matrix"), ("G32#", "Selected matrix"), ("M63#", "doughnut 1s")]
names = [("t_donut_labels", "= CHOOSECOLS( Solution!$B$5#, 5 )"), ("t_kpis", "= Solution!$B$20#"), ("t_srs_avg", "= Solution!$B$32#"),
         ("t_srs_sel", "= Solution!$G$32#"), ("t_srs_donut", "= Solution!$M$63#"),
         ("t_avg_VA … t_avg_OH", "= INDEX( t_srs_avg, , 1 … 5 )"), ("t_sel_VA … t_sel_OH", "= INDEX( t_srs_sel, , 1 … 5 )")]
series = {0: ("Donut labels", "=Solution!t_donut_labels"), 1: ("Categories", "=Solution!t_kpis"), 4: ("Donut values", "=Solution!t_srs_donut"),
          5: ("Avg %VA … Avg %OH", "=Solution!t_avg_VA …"), 6: ("Sel %VA … Sel %OH", "=Solution!t_sel_VA …")}
def ry(i): return Y0 + i*RS
for i, (ref, d) in enumerate(anchors):
    y = ry(i); s.rect(76, y, 268, BH, "#FAFAFA", LIGHT, 3)
    s.t(88, y+21, ref, 14, SPILL, weight="700", font=MONO); s.t(150, y+21, d, 12, GREY)
# deleted helper columns
y = ry(5); s.add(f'<rect x="76" y="{y}" width="268" height="{BH+RS}" rx="3" fill="none" stroke="{RED}" stroke-dasharray="4 3"/>')
s.t(88, y+22, "B63:K87", 14, FADE, weight="700", font=MONO); s.t(160, y+22, "helper columns", 12, FADE)
s.t(88, y+46, "deleted at Checkpoint B:", 12, RED, weight="700"); s.t(88, y+62, "the chart keeps rendering", 12, RED)
for i, (n, d) in enumerate(names):
    y = ry(i); s.rect(416, y, 378, BH, BLUE if i < 5 else "#E8F0F6", None, 3)
    s.t(426, y+14, n, 12, NAVY, weight="700", font=MONO); s.t(426, y+28, d, 11.5, NAVY, font=MONO)
for i in range(5):
    s.add(f'<path d="M346 {ry(i)+BH/2} H410" stroke="{GREY}" stroke-width="1.4" marker-end="url(#ah)"/>')
# internal: t_srs_avg -> t_avg_*, t_srs_sel -> t_sel_*
for a, b, off in ((2, 5, 14), (3, 6, 26)):
    s.add(f'<path d="M794 {ry(a)+BH/2} h{off} V{ry(b)+BH/2} h-{off-2}" fill="none" stroke="{SPILL}" stroke-width="1.4" marker-end="url(#ah)"/>')
for i, (n, v) in series.items():
    y = ry(i); s.rect(886, y, 238, BH, "#FAFAFA", LIGHT, 3)
    s.t(896, y+14, n, 12, NAVY, weight="700"); s.t(896, y+28, v, 11.5, SPILL, font=MONO)
    s.add(f'<path d="M796 {y+BH/2} H880" stroke="{GREY}" stroke-width="1.4" marker-end="url(#ah)"/>')
# mini radar in empty rows 2-3
cx, cy, R = 1005, ry(2)+36, 30
for k in (.5, 1): s.add(f'<circle cx="{cx}" cy="{cy}" r="{R*k}" fill="none" stroke="{LIGHT}"/>')
def pt(a, r): return cx + r*math.sin(math.radians(a)), cy - r*math.cos(math.radians(a))
for i, (v, c) in enumerate(zip([.95, .1, .15, .85, .3], [GREEN, RED, RED, GREEN, RED])):
    pts = [(cx, cy)] + [pt(i*72 + j*14.4, max(v*R, 3)) for j in range(5)]
    s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{c}" fill-opacity=".5"/>')
s.add(f'<circle cx="{cx}" cy="{cy}" r="{R+8}" fill="none" stroke="{BLUE}" stroke-width="7"/>')
# band
BY = 532
s.rect(60, BY, 1080, 66, HL, None, 4)
s.t(80, BY+26, "Why a name works where a spill reference fails", 14, NAVY, weight="700")
s.t(80, BY+50, "Excel will not keep B32# in a SERIES formula, but it keeps a name, and re-evaluates it at every calculation: the chart follows the spill.", 13, GREY)
s.t(60, 650, "The chart is now decoupled from the display cells: Stage C can replace what each name computes.", 18, weight="700")
s.save(sys.argv[1])
