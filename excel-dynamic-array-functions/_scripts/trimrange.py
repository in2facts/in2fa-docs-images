import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; XG = "#EDEDED"; LEAD = "#FCDCC6"; TRAIL = "#D5DEEA"
s = Svg(1200, 680, "TRIMRANGE trims the oversized range A1:J8 down to B2:H5, the block that holds data")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "TRIMRANGE: cut off the empty edges", 0,
         "TRIMRANGE drops blank leading and trailing rows and columns, so an oversized range stays clean.")
w1 = s.chip(60, 174, "= TRIMRANGE( PasteZone!A1:J8 )")
s.t(60+w1+16, 192, "or the shortcut", 14, GREY)
s.chip(60+w1+134, 174, "= PasteZone!A1.:.J8")
# grid
GX, GY, RN, RH, CHH = 60, 232, 40, 24, 22
cols = [("A", "", 34, "start"), ("B", "Date", 80, "start"), ("C", "Region", 54, "start"), ("D", "Salesperson", 78, "start"),
        ("E", "Product", 98, "start"), ("F", "Quantity", 56, "end"), ("G", "Unit Price", 64, "end"), ("H", "Revenue", 60, "end"),
        ("I", "", 34, "start"), ("J", "", 34, "start"), ("K", "", 24, "start")]
TW = sum(c[2] for c in cols[:-1])
data = [("05-Mar-2026", "West", "Dirk", "Laptop", "2", "950", "1,900"),
        ("12-Mar-2026", "West", "Femke", "Monitor", "8", "220", "1,760"),
        ("22-Mar-2026", "West", "Dirk", "Docking Station", "5", "180", "900")]
rows = [("1", None), ("2", "head")] + [(str(3+i), d) for i, d in enumerate(data)] + [("6", None), ("7", None), ("8", None), ("9", None)]
s.rect(GX, GY, RN, CHH, XG, LIGHT)
cx = GX+RN; xl = {}
for L, n, w, a in cols:
    xl[L] = cx; s.rect(cx, GY, w, CHH, XG, LIGHT); s.t(cx+w/2, GY+16, L, 12, GREY, "middle"); cx += w
y = GY+CHH; ytop = {}
for ri, (rn, d) in enumerate(rows):
    h = 18 if d == "dots" else RH
    ytop[rn] = y
    s.rect(GX, y, RN, h, XG, LIGHT); s.t(GX+RN/2, y+(13 if d == "dots" else 16), rn, 11, GREY, "middle")
    for ci, (L, n, w, a) in enumerate(cols):
        x = xl[L]
        if rn == "9" or L == "K": fill = "#FCFCFC"
        elif rn == "1" or L == "A": fill = LEAD
        elif ri >= 5 or L in "IJ": fill = TRAIL
        else: fill = CARD
        s.rect(x, y, w, h, fill, LIGHT)
        if d == "dots": s.t(x+w/2, y+13, "⋮", 12, FADE, "middle")
        elif fill == CARD and d == "head": s.t(x+7 if a == "start" else x+w-7, y+16, n, 12, NAVY, a, "700")
        elif fill == CARD: s.t(x+7 if a == "start" else x+w-7, y+16, d[ci-1], 12, anchor=a)
    y += h
bot = y
X0 = GX+RN
s.add(f'<rect x="{X0}" y="{GY+CHH}" width="{TW}" height="{8*RH}" fill="none" stroke="{GREY}" stroke-width="1.6" stroke-dasharray="6 4"/>')
s.rect(xl["B"], ytop["2"], xl["I"]-xl["B"], 4*RH, "none", SPILL, 0, 2.4)
s.add(f'<rect x="{xl["C"]}" y="{ytop["7"]-4}" width="{xl["H"]-xl["C"]}" height="32" rx="4" fill="{CARD}" stroke="{LIGHT}"/>')
s.t((xl["C"]+xl["H"])/2, ytop["7"]+17, "3 trailing blank rows: removed", 13, NAVY, "middle", "700")
# legend under grid
ly = bot+28
s.add(f'<line x1="{GX}" y1="{ly-4}" x2="{GX+26}" y2="{ly-4}" stroke="{GREY}" stroke-width="1.6" stroke-dasharray="6 4"/>')
s.t(GX+34, ly, "range A1:J8", 12, GREY)
s.rect(GX+140, ly-10, 24, 12, "none", SPILL, 0, 2.4); s.t(GX+172, ly, "kept: B2:H5", 12, GREY)
s.rect(GX+260, ly-10, 24, 12, LEAD, LIGHT); s.t(GX+292, ly, "removed: leading (row 1, column A)", 12, GREY)
ly += 22
s.rect(GX+260, ly-10, 24, 12, TRAIL, LIGHT); s.t(GX+292, ly, "removed: trailing (rows 6–8, columns I:J)", 12, GREY)
# right card 1: what is passed on
PX, PW = 744, 396
s.rect(PX, 214, PW, 146, CARD, LIGHT)
s.t(PX+20, 244, "What is passed on", 16, weight="700")
s.t(PX+20, 272, "PasteZone!A1:J8", 12, NAVY, weight="700", font=MONO)
s.rect(PX+20, 280, 224, 16, FADE); s.t(PX+254, 293, "8 rows × 10 columns", 13, NAVY, weight="700")
s.t(PX+20, 320, "TRIMRANGE( PasteZone!A1:J8 )", 12, NAVY, weight="700", font=MONO)
s.rect(PX+20, 328, 112, 16, ORANGE); s.t(PX+142, 341, "4 rows × 7 columns", 13, NAVY, weight="700")
# right card 2: trim modes
s.rect(PX, 376, PW, 246, CARD, LIGHT)
s.t(PX+20, 404, "trim_rows / trim_cols", 16, weight="700")
s.t(PX+20, 424, "which edges to cut off, and the shortcut for each", 13, GREY)
NR, NC, CWm, CHm = 6, 5, 14, 12
D_R, D_C = (1, 4), (1, 4)   # data rows 1-3, data cols 1-3
modes = [("1", "leading", True, False, "A1.:J8"), ("2", "trailing", False, True, "A1:.J8"), ("3", "both (default)", True, True, "A1.:.J8")]
for k, (num, lab, lead, trail, sc) in enumerate(modes):
    mx, my = PX+24+k*124, 436
    r0, r1 = (D_R[0] if lead else 0), (D_R[1] if trail else NR)
    c0, c1 = (D_C[0] if lead else 0), (D_C[1] if trail else NC)
    for r in range(NR):
        for c in range(NC):
            if r < r0 or c < c0: f = LEAD
            elif r >= r1 or c >= c1: f = TRAIL
            else: f = CARD
            s.rect(mx+c*CWm, my+r*CHm, CWm, CHm, f, LIGHT)
            if D_R[0] <= r < D_R[1] and D_C[0] <= c < D_C[1]: s.rect(mx+c*CWm+4, my+r*CHm+5, 6, 3, NAVY)
    s.rect(mx+c0*CWm, my+r0*CHm, (c1-c0)*CWm, (r1-r0)*CHm, "none", SPILL, 0, 2)
    s.num(mx+10, my+NR*CHm+24, num, 10)
    s.t(mx+26, my+NR*CHm+29, lab, 13, NAVY, weight="700")
    s.t(mx, my+NR*CHm+52, sc, 12, NAVY, weight="700", font=MONO)
ly2 = 602
s.rect(PX+20, ly2-10, 22, 12, LEAD, LIGHT); s.t(PX+50, ly2, "removed: leading", 12, GREY)
s.rect(PX+170, ly2-10, 22, 12, TRAIL, LIGHT); s.t(PX+200, ly2, "removed: trailing", 12, GREY)
s.rect(PX+322, ly2-10, 22, 12, "none", SPILL, 0, 2); s.t(PX+352, ly2, "kept", 12, GREY)
s.t(60, 650, "Select generously: TRIMRANGE passes on only the block that holds data.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
