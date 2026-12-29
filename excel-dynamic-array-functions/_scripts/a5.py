import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"
s = Svg(1200, 680, "Step A5: --( B20# = B20# ) turns the five KPI names into five 1s, giving five equal doughnut segments whose data labels are the delta pp texts from CHOOSECOLS( B5#, 5 )")
s.header("Labs", "Excel dynamic array functions", "Step A5: the doughnut ring", 0,
         "Five equal values make five equal segments; the ∆pp texts become their data labels.")
s.chip(60, 156, "M63:  = --( B20# = B20# )")
s.chip(330, 156, "labels:  = CHOOSECOLS( B5#, 5 )")
KPI = ["%VA", "%CSW", "%C2S", "%NDM", "%OH"]
LAB = ["%VA 0.4pp ↗", "%CSW 0.5pp ↗", "%C2S 6.9pp ↘", "%NDM 7.3pp ↗", "%OH 1.8pp ↗"]
def col(x, y, w, head, vals, colors=None, sub=""):
    s.t(x, y-30, head, 13, NAVY, weight="700", font=MONO)
    if sub: s.t(x, y-12, sub, 11, GREY)
    for i, v in enumerate(vals):
        s.rect(x, y+i*28, w, 28, CARD, LIGHT)
        s.t(x+8, y+i*28+19, v, 13, (colors[i] if colors else NAVY), weight="700" if colors else "400")
    s.rect(x, y, w, 5*28, "none", SPILL, 0, 1.6)
def arrow(x1, x2, y, label):
    s.add(f'<path d="M{x1} {y} H{x2}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
    s.t((x1+x2)/2, y-8, label, 11, GREY, "middle")
# ---------- left: building the values ----------
LX, LY, LW, LH = 60, 204, 560, 400
s.rect(LX, LY, LW, LH, CARD, LIGHT)
s.t(LX+20, LY+30, "1  Segment values: one 1 per KPI", 15, weight="700")
Y = LY+92
col(LX+20, Y, 90, "B20#", KPI, sub="KPI names")
arrow(LX+118, LX+170, Y+70, "compare")
col(LX+178, Y, 110, "B20# = B20#", ["TRUE"]*5, sub="each name = itself")
arrow(LX+296, LX+348, Y+70, "-- ( )")
col(LX+356, Y, 80, "M63#", ["1"]*5, sub="TRUE → 1")
s.t(LX+446, Y+60, "always one 1", 12, GREY); s.t(LX+446, Y+76, "per KPI, and it", 12, GREY); s.t(LX+446, Y+92, "grows with the list", 12, GREY)
s.t(LX+20, Y+180, "2  Segment labels: the 5th column of B5#", 15, weight="700")
s.t(LX+20, Y+206, "= CHOOSECOLS( B5#, 5 )", 13, NAVY, font=MONO)
for i, l in enumerate(LAB):
    x = LX+20 + i*106
    s.rect(x, Y+220, 102, 30, CARD, LIGHT)
    s.t(x+51, Y+240, l, 11.5, RED if "↘" in l else NAVY, "middle", "700")
s.t(LX+20, Y+274, "↗ favourable versus peers, ↘ unfavourable", 12, GREY)
# ---------- right: doughnut ----------
RX, RY, RW, RH = 640, 204, 500, 400
s.rect(RX, RY, RW, RH, CARD, LIGHT)
s.t(RX+20, RY+30, "3  Five equal segments of 72°", 15, weight="700")
cx, cy, r1, r2 = RX+250, RY+204, 86, 114
def pt(a, r): return cx + r*math.sin(math.radians(a)), cy - r*math.cos(math.radians(a))
# faint radar inside
for k in (1/3, 2/3, 1): s.add(f'<circle cx="{cx}" cy="{cy}" r="{(r1-8)*k:.1f}" fill="none" stroke="{LIGHT}"/>')
sel = [.136, .0083, .0144, .122, .040]; beh = [1, -1, -1, 1, -1]
for i in range(5):
    rr = max(sel[i]/0.14*(r1-8), 3)
    pts = [(cx, cy)] + [pt(i*72 + j*14.4, rr) for j in range(5)]
    c = GREEN if beh[i] > 0 else RED
    s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{c}" fill-opacity=".18" stroke="{c}" stroke-opacity=".35"/>')
for i in range(5):
    a0, a1 = i*72, i*72 + 72
    p = [pt(a0, r2), pt(a1, r2), pt(a1, r1), pt(a0, r1)]
    s.add(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} A{r2} {r2} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f} L{p[2][0]:.1f} {p[2][1]:.1f} A{r1} {r1} 0 0 0 {p[3][0]:.1f} {p[3][1]:.1f} Z" fill="{BLUE}" stroke="#FFFFFF" stroke-width="3"/>')
    mx, my = pt(i*72 + 36, (r1+r2)/2)
    s.t(f"{mx:.1f}", f"{my+5:.1f}", "1", 14, NAVY, "middle", "700")
    lx, ly = pt(i*72 + 36, r2 + 16)
    anc = "middle" if i == 2 else ("start" if i in (0, 1) else "end")
    s.t(f"{lx:.1f}", f"{ly + (14 if i == 2 else 4):.1f}", LAB[i], 12.5, RED if "↘" in LAB[i] else NAVY, anc, "700")
s.t(RX+20, RY+RH-16, "Doughnut series = M63#, data labels = the ∆pp texts, around the radar.", 12, GREY)
s.t(60, 650, "Five equal 1s give five equal segments, one per KPI, each labelled with its ∆pp text.", 18, weight="700")
s.save(sys.argv[1])
