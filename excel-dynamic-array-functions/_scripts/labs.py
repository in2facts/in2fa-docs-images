import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
s = Svg(1200, 680, "Labs: the radar chart lab, built three times from spilled ranges to named ranges to formula-only names with no cells, with checkpoints, common errors, stretch goals and an answer key")
s.header("Labs", "Excel dynamic array functions", "Hands-on labs", 0,
         "Longer builds that combine several functions into one realistic result.")
# ---------- left: the radar lab ----------
LX, LY, LW, LH = 60, 166, 520, 354
s.rect(LX, LY, LW, LH, CARD, LIGHT)
s.t(LX+20, LY+32, "Lab: a radar chart fed by cell-less array names", 16, weight="700")
x = LX+20
for txt in ["Advanced", "90 minutes", "MAKEARRAY · HSTACK · LAMBDA"]:
    w = len(txt)*6.8+20; s.rect(x, LY+46, w, 22, BLUE, None, 11); s.t(x+w/2, LY+61, txt, 11, NAVY, "middle", "700"); x += w+8
cx, cy, R = LX+200, LY+212, 72
kpis = ["%VA", "%CSW", "%C2S", "%NDM", "%OH"]
beh = [1, -1, -1, 1, -1]   # Behaviour: 1 = higher is better, -1 = cost, lower is better
avg = [.132, .0028, .083, .049, .0226]; sel = [.136, .0083, .0144, .122, .040]
lab = ["%VA 0.4pp ↗", "%CSW 0.5pp ↗", "%C2S 6.9pp ↘", "%NDM 7.3pp ↗", "%OH 1.8pp ↗"]
def pt(a, r): return cx + r*math.sin(math.radians(a)), cy - r*math.cos(math.radians(a))
for k in (0.33, 0.66, 1):
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{R*k:.1f}" fill="none" stroke="{LIGHT}"/>')
for i in range(5):
    x2, y2 = pt(i*72, R); s.add(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{LIGHT}"/>')
def wedge(i, v, fill, op, sw=1):
    r = max(v/0.14*R, 3); pts = [(cx, cy)] + [pt(i*72 + j*14.4, r) for j in range(5)]
    s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}" fill-opacity="{op}" stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round"/>')
for i in range(5): wedge(i, sel[i], "#C0392B" if beh[i] < 0 else GREEN, .55)
for i in range(5): wedge(i, avg[i], NAVY, 0, 2)
# doughnut ring
r1, r2 = R+12, R+26
for i in range(5):
    a0, a1 = i*72 + 1, i*72 + 71
    p = [pt(a0, r2), pt(a1, r2), pt(a1, r1), pt(a0, r1)]
    s.add(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} A{r2} {r2} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f} L{p[2][0]:.1f} {p[2][1]:.1f} A{r1} {r1} 0 0 0 {p[3][0]:.1f} {p[3][1]:.1f} Z" fill="{BLUE}" stroke="#FFFFFF" stroke-width="2"/>')
for i in range(5):
    lx, ly = pt(i*72 + 36, r2+14)
    anc = "middle" if i == 2 else ("start" if i in (0, 1) else "end")
    col = "#C0392B" if "↘" in lab[i] else NAVY
    s.t(f"{lx:.1f}", f"{ly + (14 if i == 2 else 4):.1f}", lab[i], 12, col, anc, "700")
# legend
gx = LX+396; gy = LY+96
s.add(f'<rect x="{gx+1}" y="{gy+1}" width="12" height="12" fill="none" stroke="{NAVY}" stroke-width="2"/>'); s.t(gx+22, gy+12, "Average of all", 12, GREY)
s.add(f'<rect x="{gx}" y="{gy+24}" width="14" height="14" fill="{GREEN}" fill-opacity=".55"/>'); s.t(gx+22, gy+36, "Selected: margin", 12, GREY)
s.add(f'<rect x="{gx}" y="{gy+48}" width="14" height="14" fill="#C0392B" fill-opacity=".55"/>'); s.t(gx+22, gy+60, "Selected: cost", 12, GREY)
s.add(f'<rect x="{gx}" y="{gy+72}" width="14" height="14" fill="{BLUE}"/>'); s.t(gx+22, gy+84, "KPI ring", 12, GREY)

# ---------- right: three stages ----------
RX, RY, RW, RH = 610, 166, 530, 354
s.rect(RX, RY, RW, RH, CARD, LIGHT)
s.t(RX+20, RY+32, "Built three times, each more in-memory", 16, weight="700")
stages = [("A", "Spilled ranges", "arrays live in cells", "hundreds of cells", 130, "#8C8C8C"),
          ("B", "Named ranges", "names alias the spill anchors", "hundreds of cells", 70, SPILL),
          ("C", "Formula-only names", "Name Manager only", "inputs only", 2, GREEN)]
for i, (L, t1, t2, cnt, n, col) in enumerate(stages):
    y = RY + 56 + i*96
    s.add(f'<circle cx="{RX+36}" cy="{y+24}" r="16" fill="{ORANGE if L == "C" else NAVY}"/>')
    s.t(RX+36, y+30, L, 16, "#FFFFFF", "middle", "700")
    s.t(RX+64, y+20, t1, 14, weight="700"); s.t(RX+64, y+38, t2, 12, GREY)
    gx0, gy0, sz = RX+250, y, 8
    for k in range(130):
        c, r = k % 26, k // 26
        filled = k < n
        s.rect(gx0+c*sz, gy0+r*sz, sz-1, sz-1, col if filled else "#F1F1F1", None, 1)
    s.t(gx0, gy0+58, cnt, 12, col, weight="700")
    if i < 2: s.add(f'<path d="M{RX+36} {y+46} V{y+86}" stroke="{LIGHT}" stroke-width="2" marker-end="url(#ah)"/>')
s.t(RX+20, RY+RH-30, "Example: 10 points per arc takes 2 × 50 × 5 = 500 cells", 12, GREY)
s.t(RX+20, RY+RH-12, "for the two wedge matrices alone, and zero cells in stage C.", 12, GREY)
# ---------- band ----------
s.rect(60, 536, 1080, 54, HL, None, 4)
s.t(84, 568, "Every lab includes:", 14, NAVY, weight="700")
x = 240
for t in ["✓ checkpoints", "common errors &amp; fixes", "stretch goals", "instructor answer key"]:
    w = len(t.replace("&amp;", "&"))*7.6+28
    s.rect(x, 550, w, 26, CARD, LIGHT, 13); s.t(x+w/2, 568, t, 13, NAVY, "middle"); x += w+12
s.t(60, 650, "From spilled ranges to a chart fed by names with no cell footprint at all.", 18, weight="700")
s.save(sys.argv[1])
