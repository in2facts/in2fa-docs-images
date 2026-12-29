import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
COL = [ORANGE, SPILL, GREEN, "#8C6BB1", "#70706F"]
s = Svg(1200, 680, "Step A2: B20 lists the five KPI names, D20 is the typed points-per-axis input, F20 counts the KPIs and H20 multiplies them into 25 plotted points")
s.header("Labs", "Excel dynamic array functions", "Step A2: KPI list and axis count", 0,
         "Four cells on row 20 set the size of everything that follows.")
KPI = ["%VA", "%CSW", "%C2S", "%NDM", "%OH"]
# ---------- top: sheet row 20 ----------
s.rect(60, 166, 1080, 270, CARD, LIGHT)
gx, gy, cw, rh = 140, 252, 140, 26
letters = "BCDEFGH"
items = {0: ("= CHOOSECOLS( B5#, 1 )", "5 KPI names", SPILL), 2: ("5   (typed input)", "points per axis", ORANGE),
         4: ("= ROWS( B5# )", "number of KPIs", SPILL), 6: ("= D20 * F20", "total plotted points", SPILL)}
for c in range(7):
    s.rect(gx+c*cw, gy-22, cw, 22, "#EDEDED", LIGHT); s.t(gx+c*cw+cw/2, gy-7, letters[c], 11, GREY, "middle")
for r in range(5):
    s.rect(gx-40, gy+r*rh, 40, rh, "#EDEDED", LIGHT); s.t(gx-20, gy+r*rh+19, str(20+r), 11, GREY, "middle")
    for c in range(7): s.rect(gx+c*cw, gy+r*rh, cw, rh, CARD, "#EEEEEE")
for r in range(5): s.t(gx+10, gy+r*rh+20, KPI[r], 13, NAVY)
s.rect(gx, gy, cw, 5*rh, "none", SPILL, 0, 1.8)
s.rect(gx+2*cw, gy, cw, rh, HL, ORANGE, 0, 1.8); s.t(gx+2*cw+cw-10, gy+18, "5", 14, NAVY, "end", "700")
s.rect(gx+4*cw, gy, cw, rh, "none", SPILL, 0, 1.8); s.t(gx+4*cw+cw-10, gy+20, "5", 14, NAVY, "end", "700")
s.rect(gx+6*cw, gy, cw, rh, "none", SPILL, 0, 1.8); s.t(gx+6*cw+cw-10, gy+20, "25", 14, NAVY, "end", "700")
for c, (f, why, colr) in items.items():
    x = gx + c*cw
    s.t(x+4, 196, f"{letters[c]}20", 13, colr, weight="700", font=MONO)
    s.t(x+4, 220, f, 12.5, NAVY, font=MONO)
    s.t(x+4, gy+5*rh+20, why, 12, GREY)
s.t(gx+2*cw+4, gy+5*rh+36, "colour it as an input", 11, ORANGE, style="italic")
# arrows D20 -> H20 and F20 -> H20, bottom centre to bottom centre
hx, hy = gx+6*cw+cw/2, gy+rh+6
for c, col, yl in ((2, ORANGE, gy+rh+52), (4, SPILL, gy+rh+30)):
    x0 = gx+c*cw+cw/2
    s.add(f'<path d="M{x0} {gy+rh} C {x0} {yl}, {hx} {yl}, {hx} {hy}" fill="none" stroke="{col}" stroke-width="1.4" marker-end="url(#ah)"/>')
s.t(gx+6*cw+cw/2, gy+rh+80, "5 × 5 = 25", 13, NAVY, "middle", "700")
# ---------- bottom left: points per axis ----------
s.rect(60, 452, 660, 152, CARD, LIGHT)
s.t(80, 478, "Points per axis (D20): from spike to wedge", 15, weight="700")
def shape(cx, cy, n, lab):
    s.add(f'<circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="{LIGHT}"/>')
    step = 360/(5*n)
    for j in range(5*n):
        a = math.radians(j*step); s.add(f'<line x1="{cx}" y1="{cy}" x2="{cx+46*math.sin(a):.1f}" y2="{cy-46*math.cos(a):.1f}" stroke="{LIGHT}" stroke-width="0.6"/>')
    pts = [(cx, cy)] + [(cx+40*math.sin(math.radians(j*step)), cy-40*math.cos(math.radians(j*step))) for j in range(n)]
    if n == 1:
        s.add(f'<line x1="{cx}" y1="{cy}" x2="{pts[1][0]:.1f}" y2="{pts[1][1]:.1f}" stroke="{ORANGE}" stroke-width="3"/>')
    else:
        s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{ORANGE}" fill-opacity=".4" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>')
    for a, b in pts[1:]: s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.6" fill="{ORANGE}"/>')
    s.t(cx+60, cy-10, f"D20 = {n}", 13, NAVY, weight="700"); s.t(cx+60, cy+8, lab, 12, GREY)
shape(140, 550, 1, "a spike"); shape(340, 550, 3, "a narrow wedge"); shape(540, 550, 5, "a smooth wedge")
# ---------- bottom right: 25 categories ----------
s.rect(740, 452, 400, 152, CARD, LIGHT)
s.t(760, 478, "H20 = 25 radar categories", 15, weight="700")
cx, cy = 820, 550
for j in range(25):
    a0, a1 = math.radians(j*14.4+1.5), math.radians((j+1)*14.4-1.5)
    r1, r2 = 30, 44
    p = [(cx+r2*math.sin(a0), cy-r2*math.cos(a0)), (cx+r2*math.sin(a1), cy-r2*math.cos(a1)), (cx+r1*math.sin(a1), cy-r1*math.cos(a1)), (cx+r1*math.sin(a0), cy-r1*math.cos(a0))]
    s.add(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} A{r2} {r2} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f} L{p[2][0]:.1f} {p[2][1]:.1f} A{r1} {r1} 0 0 0 {p[3][0]:.1f} {p[3][1]:.1f} Z" fill="{COL[j//5]}" fill-opacity=".7"/>')
s.t(890, 534, "5 KPIs × 5 points", 13, NAVY, weight="700")
s.t(890, 554, "one block of 5 categories", 12, GREY)
s.t(890, 572, "per KPI, starting at 12 o'clock", 12, GREY)
s.t(60, 650, "Checkpoint: B20# lists the 5 KPIs, D20 = 5, F20 = 5 and H20 = 25.", 18, weight="700")
s.save(sys.argv[1])
