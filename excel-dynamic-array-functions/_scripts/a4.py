import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"
COL = [ORANGE, SPILL, GREEN, "#8C6BB1", "#70706F"]
KPI = ["VA", "CSW", "C2S", "NDM", "OH"]
s = Svg(1200, 680, "Step A4: INDEX with an empty row argument pulls each column out of the Average and Selected matrices, giving 10 single-column series for the radar chart")
s.header("Labs", "Excel dynamic array functions", "Step A4: one column per series", 0,
         "A radar series needs a single column: INDEX pulls each of the 5 columns out of both matrices, 10 series in all.")
s.chip(60, 156, "= INDEX( B32#, , 1 )")
s.t(250, 175, "an empty row_num argument means all rows: here all 25 rows of column 1", 14, GREY)
RH = 5
def matrix(x, y, cw, title, sub, letters):
    s.t(x, y-30, title, 15, weight="700"); s.t(x + len(title.replace("&amp;","&"))*8.2 + 10, y-30, sub, 13, GREY)
    for c in range(5):
        s.rect(x+c*cw, y-18, cw-2, 16, "#EDEDED"); s.t(x+c*cw+cw/2-1, y-6, letters[c], 11, GREY, "middle")
        for r in range(25):
            on = r//5 == c
            s.add(f'<rect x="{x+c*cw}" y="{y+r*RH}" width="{cw-2}" height="{RH}" fill="{COL[c] if on else CARD}" fill-opacity="{.6 if on else 1}" stroke="{LIGHT}" stroke-width="0.4"/>')
    s.rect(x, y, 5*cw-2, 25*RH, "none", SPILL, 0, 1.6)
def strips(x0, y, src, pref, cells, xm, cw, my):
    for c in range(5):
        x = x0 + c*104
        # arrow from matrix column to strip
        mx = xm + c*cw + cw/2 - 1
        s.add(f'<path d="M{mx} {my+25*RH+6} C {mx} {my+25*RH+40}, {x+20} {y-44}, {x+20} {y-8}" fill="none" stroke="{GREY}" stroke-width="1.3" marker-end="url(#ah)"/>')
        for r in range(25):
            on = r//5 == c
            s.add(f'<rect x="{x}" y="{y+r*RH}" width="40" height="{RH}" fill="{COL[c] if on else CARD}" fill-opacity="{.6 if on else 1}" stroke="{LIGHT}" stroke-width="0.4"/>')
        s.rect(x, y, 40, 25*RH, "none", SPILL, 0, 1.6)
        s.t(x+20, y+25*RH+18, f"{cells[c]}#", 12, SPILL, "middle", "700", font=MONO)
        s.t(x+20, y+25*RH+36, f"{pref} %{KPI[c]}", 12, COL[c], "middle", "700")
        s.t(x+48, y+12, f"n={c+1}", 11, FADE)
MY, SY = 236, 452
matrix(100, MY, 54, "Average matrix", "B32#: 25 × 5", "BCDEF")
matrix(640, MY, 54, "Selected matrix", "G32#: 25 × 5", "GHIJK")
strips(60, SY, "B32#", "Avg", ["B63", "C63", "D63", "E63", "F63"], 100, 54, MY)
strips(600, SY, "G32#", "Sel", ["G63", "H63", "I63", "J63", "K63"], 640, 54, MY)
s.t(384, MY+60, "= INDEX( B32#, , n )", 12, NAVY, weight="700", font=MONO); s.t(384, MY+78, "n = column 1 … 5", 12, GREY)
s.t(924, MY+60, "= INDEX( G32#, , n )", 12, NAVY, weight="700", font=MONO); s.t(924, MY+78, "n = column 1 … 5", 12, GREY)
s.add(f'<line x1="580" y1="200" x2="580" y2="620" stroke="{LIGHT}" stroke-dasharray="4 4"/>')
s.t(60, 656, "5 columns × 2 matrices = 10 single-column series, each 25 rows: one per wedge on the radar.", 18, weight="700")
s.save(sys.argv[1])
