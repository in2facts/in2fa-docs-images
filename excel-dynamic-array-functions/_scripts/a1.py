import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 680, "Step A1: HSTACK combines the KPI names, the selected and average values, the absolute variance and a delta pp label with an arrow into one 5 by 5 spill in B5")
s.header("Labs", "Excel dynamic array functions", "Step A1: one HSTACK summary", 0,
         "Five columns side by side, spilled from B5 into B5:F9: the base for every later step.")
s.chip(60, 156, "= HSTACK( tblKPI[KPI], tblKPI[Selected Comp], tblKPI[Avg All], ABS( Sel - Avg ), label )")
KPI = ["%VA", "%CSW", "%C2S", "%NDM", "%OH"]
BEH = ["1", "-1", "-1", "1", "-1"]
SEL = ["13.58%", "-0.83%", "-1.44%", "12.19%", "-4.04%"]
AVG = ["13.21%", "-0.28%", "-8.34%", "4.91%", "-2.26%"]
R_SEL = ["13.6%", "-0.8%", "-1.4%", "12.2%", "-4.0%"]
R_AVG = ["13.2%", "-0.3%", "-8.3%", "4.9%", "-2.3%"]
VAR = ["0.4%", "0.5%", "6.9%", "7.3%", "1.8%"]
LAB = ["%VA 0.4pp ↗", "%CSW 0.5pp ↗", "%C2S 6.9pp ↘", "%NDM 7.3pp ↗", "%OH 1.8pp ↗"]
RH = 26
def cell(x, y, w, txt, fill=CARD, color=NAVY, anchor="start", weight="400", mono=False, size=12):
    s.rect(x, y, w, RH, fill, LIGHT)
    tx = x+8 if anchor == "start" else (x+w-8 if anchor == "end" else x+w/2)
    s.t(tx, y+17, txt, size, color, anchor, weight, font=MONO if mono else None)
# ---------- left: tblKPI ----------
s.rect(60, 204, 380, 228, CARD, LIGHT)
s.t(76, 230, "tblKPI", 15, weight="700", font=MONO); s.t(140, 230, "the source table", 13, GREY)
cols = [("KPI", 62, KPI, "start"), ("Behaviour", 86, BEH, "end"), ("Selected Comp", 110, SEL, "end"), ("Avg All", 90, AVG, "end")]
x = 76
for h, w, vals, anc in cols:
    cell(x, 246, w, h, NAVY, "#FFFFFF", "start", "700", size=11.5)
    for r, v in enumerate(vals): cell(x, 246+RH*(r+1), w, v, HL if r == 2 else CARD, anchor=anc)
    x += w
s.rect(76, 246, 348, RH*6, "none", GREEN, 0, 1.6)
s.add(f'<path d="M446 330 H470" stroke="{GREY}" stroke-width="1.8" marker-end="url(#ah)"/>')
# ---------- right: result ----------
s.rect(480, 204, 660, 228, CARD, LIGHT)
s.t(496, 230, "B5#", 15, SPILL, weight="700", font=MONO); s.t(536, 230, "5 rows × 5 columns", 13, GREY)
rc = [("B", "KPI", "tblKPI[KPI]", 84, KPI, "start"), ("C", "Selected", "[Selected Comp]", 104, R_SEL, "end"),
      ("D", "Avg", "[Avg All]", 84, R_AVG, "end"), ("E", "Variance%", "ABS( Sel - Avg )", 110, VAR, "end"),
      ("F", "∆pp label", "KPI &amp; pp &amp; arrow", 158, LAB, "start")]
x0 = 520; x = x0
for i, (L, h, expr, w, vals, anc) in enumerate(rc):
    s.t(x+w/2, 252, L, 11, FADE, "middle")
    cell(x, 258, w, h, NAVY, "#FFFFFF", "start", "700", size=11.5)
    for r, v in enumerate(vals):
        col = (RED if "↘" in v else NAVY) if i == 4 else NAVY
        cell(x, 258+RH*(r+1), w, v, HL if r == 2 else CARD, col, anc, "700" if i == 4 else "400")
    s.t(x+w/2, 258+RH*6+16, expr, 10.5, SPILL, "middle", font=MONO)
    x += w
for r in range(6): s.t(x0-10, 258+RH*r+17, str(4+r) if r else "", 11, FADE, "end")
s.rect(x0, 258+RH, x-x0, RH*5, "none", SPILL, 0, 1.8)
# ---------- bottom: arrow logic and pp ----------
s.rect(60, 448, 640, 156, CARD, LIGHT)
s.t(80, 476, "The arrow: ↗ is always favourable versus peers", 15, weight="700")
s.t(80, 504, "Behaviour = 1", 13, NAVY, weight="700", font=MONO); s.t(200, 504, "higher is better (income):", 13, GREY); s.t(380, 504, "↗ when Selected > Avg", 13, GREEN, weight="700")
s.t(80, 530, "Behaviour = -1", 13, NAVY, weight="700", font=MONO); s.t(200, 530, "lower is better (cost):", 13, GREY); s.t(380, 530, "↗ when Selected &lt; Avg", 13, GREEN, weight="700")
s.rect(80, 548, 600, 40, HL, None, 4)
s.t(94, 573, "%C2S is a cost, and Selected (-1.44%) is above Avg (-8.34%): worse, so", 13, NAVY)
s.t(494, 573, "↘", 15, RED, weight="700")
s.rect(720, 448, 420, 156, CARD, LIGHT)
s.t(740, 476, "pp, not %", 15, weight="700")
s.t(740, 504, "13.58% - 13.21% = 0.37 pp", 13, NAVY, weight="700", font=MONO)
s.t(740, 526, "the gap between two percentages is in", 13, GREY)
s.t(740, 544, "percentage points, not 0.37 %", 13, GREY)
s.t(740, 574, 'TEXT( 100 * ABS( … ), "0.0pp" )  →  0.4pp', 12, SPILL, font=MONO)
s.t(60, 650, "Checkpoint A1: the first row reads %VA | 13.6% | 13.2% | 0.4% | %VA 0.4pp ↗.", 18, weight="700")
s.save(sys.argv[1])
