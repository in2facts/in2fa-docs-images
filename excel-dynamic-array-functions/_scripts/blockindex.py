import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
COL = [ORANGE, SPILL, GREEN, "#8C6BB1", "#70706F"]
KPI = ["%VA", "%CSW", "%C2S", "%NDM", "%OH"]
s = Svg(1200, 680, "How the block index works: INT( (r-1) / v_n_pts ) + 1 turns row numbers 1 to 25 into block numbers 1 to 5, five rows per block")
s.header("Labs", "Excel dynamic array functions", "The block index", 0,
         "Which block, and so which KPI column, does row r belong to? Four small steps, here with v_n_pts = 5.")
s.chip(60, 156, "block index for row r  =  INT( ( r - 1 ) / v_n_pts ) + 1")
LX, CW, X0 = 60, 37, 222
rows = [("r", "the row number", lambda r: str(r)),
        ("r - 1", "count from 0", lambda r: str(r-1)),
        ("( r - 1 ) / 5", "+1 every 5 rows", lambda r: ("%g" % ((r-1)/5))),
        ("INT( … )", "drop the fraction", lambda r: str((r-1)//5)),
        ("INT( … ) + 1", "count from 1 again", lambda r: str((r-1)//5+1))]
Y0, RH = 230, 46
for b in range(5):
    x = X0 + b*5*CW
    s.add(f'<path d="M{x+3} {Y0-8} v-6 H{x+5*CW-3} v6" fill="none" stroke="{COL[b]}" stroke-width="1.6"/>')
    s.t(x+5*CW/2, Y0-20, f"block {b+1} · {KPI[b]}", 12, COL[b], "middle", "700")
for i, (lab, why, f) in enumerate(rows):
    y = Y0 + i*RH
    s.t(LX, y+18, lab, 14, NAVY, weight="700", font=MONO)
    s.t(LX, y+35, why, 12, GREY)
    last = i == len(rows)-1
    for r in range(1, 26):
        b = (r-1)//5; x = X0 + (r-1)*CW
        op = .55 if last else (.28 if i >= 3 else .10)
        s.add(f'<rect x="{x}" y="{y+4}" width="{CW-3}" height="{RH-10}" rx="3" fill="{COL[b]}" fill-opacity="{op}"/>')
        s.t(x+(CW-3)/2, y+27, f(r), 13 if i != 2 else 11, NAVY, "middle", "700" if last else "400")
    if i < len(rows)-1:
        s.add(f'<line x1="{X0}" y1="{y+RH-3}" x2="{X0+25*CW-3}" y2="{y+RH-3}" stroke="{LIGHT}" stroke-dasharray="2 3"/>')
# highlight r = 7
hx = X0 + 6*CW
s.rect(hx-3, Y0-1, CW+3, 5*RH-2, "none", NAVY, 5, 2)
# ---------- worked example ----------
EY, EH = 476, 128
s.rect(60, EY, 620, EH, CARD, LIGHT)
s.t(80, EY+28, "Worked example: row 7", 15, weight="700")
s.t(80, EY+56, "INT( ( 7 - 1 ) / 5 ) + 1  =  INT( 1.2 ) + 1  =  2", 14, NAVY, font=MONO)
s.t(80, EY+84, "Row 7 sits in block 2, so in the matrix only column c = 2 gets a value:", 13, GREY)
vals = ["0", "0.8%", "0", "0", "0"]
for c in range(5):
    x = 80 + c*78
    on = c == 1
    s.rect(x, EY+94, 74, 24, COL[1] if on else CARD, LIGHT if not on else None, 0)
    if on: s.add(f'<rect x="{x}" y="{EY+94}" width="74" height="24" fill="#FFFFFF" fill-opacity=".6"/>')
    s.t(x+66, EY+111, vals[c], 12, NAVY if on else FADE, "end", "700" if on else "400")
    s.t(x+6, EY+111, f"c={c+1}", 10, FADE)
s.t(80+5*78+10, EY+111, "IF( block = c, value, 0 )", 12, GREY, font=MONO)
# ---------- other v_n_pts ----------
s.rect(700, EY, 440, EH, CARD, LIGHT)
s.t(720, EY+28, "Change v_n_pts to 3", 15, weight="700")
s.t(720, EY+50, "blocks of 3 rows, 15 rows in total: coarser wedges", 13, GREY)
for r in range(1, 16):
    b = (r-1)//3; x = 720 + (r-1)*26
    s.add(f'<rect x="{x}" y="{EY+64}" width="23" height="24" rx="3" fill="{COL[b]}" fill-opacity=".55"/>')
    s.t(x+11.5, EY+81, str(b+1), 12, NAVY, "middle", "700")
    s.t(x+11.5, EY+104, str(r), 10, GREY, "middle")
s.t(720, EY+120, "row r", 10, FADE)
s.t(60, 650, "Rows 1–5 give block 1, rows 6–10 block 2, and so on: one block of rows per KPI.", 18, weight="700")
s.save(sys.argv[1])
