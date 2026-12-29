import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
COL = [ORANGE, SPILL, GREEN, "#8C6BB1", "#70706F"]
KPI = ["%VA", "%CSW", "%C2S", "%NDM", "%OH"]
AVG = [13.21, -0.28, -8.34, 4.91, -2.26]; SEL = [13.58, -0.83, -1.44, 12.19, -4.04]
s = Svg(1200, 680, "Step A3: one MAKEARRAY recipe builds two 25 by 5 block-diagonal matrices, Average in B32 and Selected in G32, with ABS turning negative cost values into positive magnitudes")
s.header("Labs", "Excel dynamic array functions", "Step A3: two block-diagonal matrices", 0,
         "One MAKEARRAY recipe, run twice: once on Avg All into B32, once on Selected Comp into G32.")
# ---------- formula anatomy ----------
CWF = 8.25; FX, FY = 76, 196
s.rect(60, 166, 1080, 104, CARD, LIGHT)
segs = [("= MAKEARRAY( ", None, ""), ("H20", "25 rows", ""), (", ", None, ""), ("F20", "5 columns", ""), (", ", None, ""),
        ("LAMBDA( r, c,", "each cell: r, c", ""), (" ", None, ""), ("IF( INT( ( r - 1 ) / D20 ) + 1 = c,", "in its own block?", ""),
        (" ", None, ""), ("ABS( INDEX( tblKPI[Avg All], c ) )", "KPI c's value, made positive", ""), (", ", None, ""), ("0", "else 0", ""), (" ) ) )", None, "")]
x = FX; full = "".join(t for t, _, _ in segs)
s.add(f'<text x="{FX}" y="{FY}" font-family="{MONO}" font-size="15" fill="{NAVY}" xml:space="preserve">{full}</text>')
for txt, lab, _ in segs:
    w = len(txt)*CWF
    if lab:
        a, b = x+2, x+w-2
        s.add(f'<path d="M{a:.1f} {FY+10} v5 H{b:.1f} v-5" fill="none" stroke="{ORANGE}" stroke-width="1.5"/>')
        s.t(f"{(a+b)/2:.1f}", FY+(50 if txt == "F20" else 34), lab, 12, NAVY, "middle", "700")
        if txt == "F20": s.add(f'<line x1="{(a+b)/2:.1f}" y1="{FY+16}" x2="{(a+b)/2:.1f}" y2="{FY+38}" stroke="{ORANGE}" stroke-width="1"/>')
    x += w
s.t(FX, FY+68, "For the Selected matrix in G32, only the source column changes: tblKPI[Selected Comp].", 12, GREY)
# ---------- matrices ----------
s.rect(60, 286, 660, 318, CARD, LIGHT)
RH, CW = 9, 50
def matrix(x0, y0, title, src, vals, letters):
    s.t(x0, y0-40, title, 14, SPILL, weight="700", font=MONO)
    s.t(x0+46, y0-40, src, 12, GREY)
    for c in range(5):
        s.rect(x0+c*CW, y0-22, CW, 18, COL[c]); s.t(x0+c*CW+CW/2, y0-9, KPI[c], 10.5, "#FFFFFF", "middle", "700")
        s.t(x0+c*CW+CW/2, y0-26, letters[c], 9.5, FADE, "middle")
        for r in range(25):
            on = r//5 == c
            s.add(f'<rect x="{x0+c*CW}" y="{y0+r*RH}" width="{CW}" height="{RH}" fill="{COL[c] if on else CARD}" fill-opacity="{.3 if on else 1}" stroke="{LIGHT}" stroke-width="0.4"/>')
        s.t(x0+c*CW+CW/2, y0+c*5*RH+5*RH/2+4, f"{abs(vals[c]):.2f}%", 10, NAVY, "middle", "700")
    s.rect(x0, y0, 5*CW, 25*RH, "none", SPILL, 0, 1.6)
    s.t(x0, y0+25*RH+18, "every other cell = 0", 11, FADE)
matrix(84, 352, "B32#", "Average ← tblKPI[Avg All]", AVG, "BCDEF")
matrix(424, 352, "G32#", "Selected ← tblKPI[Selected Comp]", SEL, "GHIJK")
# ---------- ABS card ----------
s.rect(740, 286, 400, 318, CARD, LIGHT)
s.t(760, 314, "Why ABS( … )", 15, weight="700")
s.t(760, 336, "Costs are stored negative; a radar plots distance", 12, GREY)
s.t(760, 352, "from the centre, so ABS keeps every wedge outward.", 12, GREY)
hx, hy = 760, 368
for i, (h, w) in enumerate([("KPI", 70), ("Avg All", 100), ("", 30), ("plotted", 100)]):
    pass
xs = [760, 830, 930, 960]
s.rect(760, hy, 300, 24, NAVY)
for x, h in zip(xs, ["KPI", "Avg All", "", "ABS"]): s.t(x+8, hy+16, h, 11.5, "#FFFFFF", weight="700")
for r in range(5):
    y = hy + 24 + r*28
    neg = AVG[r] < 0
    s.rect(760, y, 300, 28, HL if neg else CARD, LIGHT)
    s.t(768, y+19, KPI[r], 12, NAVY, weight="700")
    s.t(920, y+19, f"{AVG[r]:.2f}%", 12, RED if neg else NAVY, "end")
    s.t(945, y+19, "→", 12, GREY, "middle")
    s.t(1050, y+19, f"{abs(AVG[r]):.2f}%", 12, NAVY, "end", "700")
s.t(760, hy+24+5*28+22, "Without ABS, a cost wedge folds inward", 12, GREY)
s.t(760, hy+24+5*28+38, "and reads as \"better\".", 12, GREY)
s.t(60, 650, "Checkpoint A3: B32# and G32# are 25 × 5; each KPI's value fills only its own 5-row block.", 18, weight="700")
s.save(sys.argv[1])
