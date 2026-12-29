import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 680, "Step A6: the radar chart gets 10 radar series from the B63 to K63 spills plus one doughnut series, giving 10 wedges inside a ring of delta pp labels; a typed spill reference is frozen to a static range")
s.header("Labs", "Excel dynamic array functions", "Step A6: the radar chart", 0,
         "Insert → Radar → Filled Radar, then add 10 radar series and one doughnut series in Select Data.")
KPI = ["VA", "CSW", "C2S", "NDM", "OH"]
LAB = ["%VA 0.4pp ↗", "%CSW 0.5pp ↗", "%C2S 6.9pp ↘", "%NDM 7.3pp ↗", "%OH 1.8pp ↗"]
avg = [.132, .0028, .083, .049, .0226]; sel = [.136, .0083, .0144, .122, .040]; beh = [1, -1, -1, 1, -1]
# ---------- left: series list ----------
LX, LY, LW, LH = 60, 166, 560, 352
s.rect(LX, LY, LW, LH, CARD, LIGHT)
s.t(LX+20, LY+28, "Select Data: 11 series", 15, weight="700")
hx = LX+20; hy = LY+44
s.rect(hx, hy, LW-40, 22, "#EDEDED")
for x, t in [(hx+8, "Series name"), (hx+150, "Series values"), (hx+400, "Chart type")]: s.t(x, hy+15, t, 11, GREY, weight="700")
rows = [(f"Avg %{k}", f"='Solution'!$" + c + "$63#", "Filled radar", NAVY) for k, c in zip(KPI, "BCDEF")] + \
       [(f"Sel %{k}", f"='Solution'!$" + c + "$63#", "Filled radar", GREEN if b > 0 else RED) for k, c, b in zip(KPI, "GHIJK", beh)] + \
       [("Donut", "='Solution'!$M$63#", "Doughnut", BLUE)]
for i, (n, v, ty, c) in enumerate(rows):
    y = hy + 22 + i*21
    if i % 2: s.rect(hx, y, LW-40, 21, "#FAFAFA")
    s.rect(hx+6, y+6, 9, 9, c if n.startswith("Sel") or n == "Donut" else "none", NAVY if n.startswith("Avg") else None, 0, 1.4)
    s.t(hx+22, y+15, n, 12, NAVY, weight="700")
    s.t(hx+150, y+15, v, 11.5, NAVY, font=MONO)
    s.t(hx+400, y+15, ty, 12, GREY)
cy0 = hy + 22 + 11*21 + 10
s.t(hx, cy0+16, "Category labels:", 12, NAVY, weight="700")
s.t(hx+110, cy0+16, "='Solution'!$B$20#", 11.5, NAVY, font=MONO)
s.t(hx+260, cy0+16, "the 5 KPI names", 12, GREY)
# ---------- right: chart ----------
RX, RY, RW, RH = 640, 166, 500, 352
s.rect(RX, RY, RW, RH, CARD, LIGHT)
s.t(RX+20, RY+28, "Result: 10 wedges and the ∆pp ring", 15, weight="700")
cx, cy, R = RX+210, RY+190, 84
r1, r2 = R+10, R+30
def pt(a, r): return cx + r*math.sin(math.radians(a)), cy - r*math.cos(math.radians(a))
for k in (1/3, 2/3, 1): s.add(f'<circle cx="{cx}" cy="{cy}" r="{R*k:.1f}" fill="none" stroke="{LIGHT}"/>')
def wedge(i, v, fill, op, stroke, sw):
    r = max(v/0.14*R, 3); pts = [(cx, cy)] + [pt(i*72 + j*14.4, r) for j in range(5)]
    s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
for i in range(5):
    c = GREEN if beh[i] > 0 else RED; wedge(i, sel[i], c, .55, c, 1)
for i in range(5): wedge(i, avg[i], "none", 0, NAVY, 2)
for i in range(5):
    a0, a1 = i*72 + 1, i*72 + 71
    p = [pt(a0, r2), pt(a1, r2), pt(a1, r1), pt(a0, r1)]
    s.add(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} A{r2} {r2} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f} L{p[2][0]:.1f} {p[2][1]:.1f} A{r1} {r1} 0 0 0 {p[3][0]:.1f} {p[3][1]:.1f} Z" fill="{BLUE}"/>')
    lx, ly = pt(i*72 + 36, r2 + 14)
    anc = "middle" if i == 2 else ("start" if i in (0, 1) else "end")
    s.t(f"{lx:.1f}", f"{ly + (12 if i == 2 else 4):.1f}", LAB[i], 12, RED if "↘" in LAB[i] else NAVY, anc, "700")
gx, gy = RX+372, RY+60
s.add(f'<rect x="{gx+1}" y="{gy+1}" width="12" height="12" fill="none" stroke="{NAVY}" stroke-width="2"/>'); s.t(gx+20, gy+12, "Avg (5 series)", 11, GREY)
s.add(f'<rect x="{gx}" y="{gy+22}" width="14" height="14" fill="{GREEN}" fill-opacity=".55"/>'); s.t(gx+20, gy+34, "Sel: margin", 11, GREY)
s.add(f'<rect x="{gx}" y="{gy+44}" width="14" height="14" fill="{RED}" fill-opacity=".55"/>'); s.t(gx+20, gy+56, "Sel: cost", 11, GREY)
s.add(f'<rect x="{gx}" y="{gy+66}" width="14" height="14" fill="{BLUE}"/>'); s.t(gx+20, gy+78, "Donut (KPI ring)", 11, GREY)
# ---------- gotcha band ----------
BY = 532
s.rect(60, BY, 1080, 66, HL, None, 4)
s.t(80, BY+24, "Gotcha: a typed spill reference is frozen", 14, NAVY, weight="700")
s.t(80, BY+48, "You type", 13, GREY)
s.t(146, BY+48, "='Solution'!$B$63#", 13, NAVY, weight="700", font=MONO)
s.add(f'<path d="M306 {BY+44} H350" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(358, BY+48, "Excel stores", 13, GREY)
s.t(440, BY+48, "='Solution'!$B$63:$B$87", 13, RED, weight="700", font=MONO)
s.t(640, BY+48, "a static range: new rows are not followed. Stage B fixes this with names.", 13, GREY)
s.t(60, 650, "Ten radar series and one doughnut series: the chart of Figure 1, still bound to cells.", 18, weight="700")
s.save(sys.argv[1])
