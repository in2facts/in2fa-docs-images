import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"
C1, C2 = "#E1ECF6", "#E3F1E8"
s = Svg(1200, 680, "Multiple OR conditions in FILTER: ( --( criteria 1 ) + --( criteria 2 ) ) > 0 counts the matches per row, then turns the count into TRUE or FALSE")
s.header("Fundamentals", "Excel dynamic array functions", "Multiple OR conditions in FILTER", 0,
         "Count the matching criteria per row, then turn that count back into TRUE or FALSE with > 0.")
s.returns("TABLE", 150)
def seg(x, y, parts, size, cw):
    for txt, col, wt in parts:
        s.t(x, y, txt, size, col, weight=wt, font=MONO); x += len(txt)*cw
    return x
# ---------- pattern ----------
FY = 188
s.rect(60, FY, 1080, 90, CARD, LIGHT)
s.t(84, FY+24, "The pattern", 13, GREY, weight="700")
cw = 11.55
x0 = 84
parts = [("( ", NAVY, "400"), ("--( criteria 1 )", SPILL, "700"), (" + ", ORANGE, "700"), ("--( criteria 2 )", GREEN, "700"), (" )", NAVY, "400"), (" > 0", ORANGE, "700")]
x = x0; P = []
for txt, col, wt in parts:
    P.append((x, x+len(txt)*cw)); s.t(x, FY+52, txt, 21, col, weight=wt, font=MONO); x += len(txt)*cw
notes = [(1, "1 or 0", SPILL), (3, "1 or 0", GREEN), (2, "adds: 0, 1 or 2", ORANGE), (5, "TRUE or FALSE", ORANGE)]
for k, t_, col in notes:
    a_, b_ = P[k]
    s.t((a_+b_)/2, FY+75, t_, 12, col, "middle", "700")
s.t(700, FY+26, "applied: Region North or Product Laptop", 12, GREY)
seg(700, FY+47, [('= FILTER( tblSales,', NAVY, "400")], 12.5, 6.9)
seg(700, FY+64, [('  ( --( tblSales[Region] = "North" )', NAVY, "400")], 12.5, 6.9)
seg(700, FY+81, [('  + --( tblSales[Product] = "Laptop" ) ) > 0 )', NAVY, "400")], 12.5, 6.9)
# ---------- evaluation table ----------
TY = 288
s.rect(60, TY, 1080, 190, CARD, LIGHT)
cols = [("Salesperson", 104, None), ("Region", 74, None), ("Product", 84, None), ("Revenue", 80, None),
        ('--( Region = "North" )', 164, C1), ('--( Product = "Laptop" )', 176, C2),
        ("matches", 84, HL), ("> 0", 84, HL), ("kept", 76, None)]
rows = [("Anke", "North", "Laptop", 1200), ("Bram", "South", "Monitor", 800), ("Carla", "North", "Monitor", 950),
        ("Femke", "West", "Laptop", 700), ("Els", "North", "Laptop", 1500)]
tx, ty, rh = 84, TY+14, 25
x = tx
for name, w, f in cols:
    s.rect(x, ty, w, rh, NAVY, "#C4C5C5", 0, 0.8)
    mono = name.startswith("--") or name == "> 0"
    s.t(x+w/2, ty+17, name, 11.5 if mono else 12, "#FFFFFF", "middle", "700", font=MONO if mono else None)
    x += w
for r, (n, rg, pr, rev) in enumerate(rows):
    y = ty + rh*(r+1)
    c1 = 1 if rg == "North" else 0
    c2 = 1 if pr == "Laptop" else 0
    m = c1 + c2
    vals = [n, rg, pr, f"{rev:,}", str(c1), str(c2), str(m), "TRUE" if m > 0 else "FALSE", "✓" if m > 0 else ""]
    x = tx
    for k, ((name, w, f), v) in enumerate(zip(cols, vals)):
        fill = f if (f and k in (4, 5) and v == "1") else (HL if (k == 6 and m == 2) else CARD)
        s.rect(x, y, w, rh, fill, "#C4C5C5", 0, 0.8)
        if k < 3:
            s.t(x+8, y+17, v, 13, NAVY)
        elif k == 3:
            s.t(x+w-8, y+17, v, 13, NAVY, "end")
        elif k == 7:
            s.t(x+w/2, y+17, v, 12.5, GREEN if m else RED, "middle", "700", font=MONO)
        elif k == 8:
            s.t(x+w/2, y+18, v, 16, GREEN, "middle", "700")
        else:
            s.t(x+w/2, y+17, v, 14, NAVY if v != "0" else FADE, "middle", "700" if v != "0" else "400", font=MONO)
        x += w
    if m == 2:
        mx = tx + sum(w for _, w, _ in cols[:6])
        s.rect(mx, y, 84, rh, "none", ORANGE, 0, 2)
# note on 2
nx = tx + sum(w for _, w, _ in cols) + 16
s.t(nx, ty+rh*1+17, "both match:", 12, ORANGE, weight="700")
s.t(nx, ty+rh*1+32, "2, not 1", 12, ORANGE, weight="700")
s.t(nx, ty+rh*5+17, "both match", 12, ORANGE, weight="700")
s.t(tx, TY+180, "-- turns each TRUE / FALSE into 1 / 0, + counts the matches, > 0 turns the count back into TRUE / FALSE.", 12, GREY)
# ---------- why ----------
SY = 488
s.rect(60, SY, 1080, 140, CARD, LIGHT)
s.rect(60, SY, 5, 140, ORANGE)
s.t(84, SY+26, "Why > 0?", 16, weight="700")
s.t(180, SY+26, "Rows that match both criteria give 2. FILTER keeps them anyway, but SUMPRODUCT counts their revenue twice.", 13, NAVY)
s.t(180, SY+44, "Both versions, with a comma or with ×, give the same result:", 12, GREY)
R = '--( tblSales[Region] = "North" )'; P_ = '--( tblSales[Product] = "Laptop" )'
G = [(RED, "✗", ["SUMPRODUCT( " + R + " + " + P_ + ", tblSales[Revenue] )",
                 "SUMPRODUCT( ( " + R + " + " + P_ + " ) * tblSales[Revenue] )"], "7,050", ["wrong:", "Anke and Els twice"]),
     (GREEN, "✓", ["SUMPRODUCT( --( ( " + R + " + " + P_ + " ) > 0 ), tblSales[Revenue] )",
                   "SUMPRODUCT( ( ( " + R + " + " + P_ + " ) > 0 ) * tblSales[Revenue] )"], "4,350", ["right:", "each kept row once"])]
for i, (col, mk, fxs, res, note) in enumerate(G):
    y0 = SY + 66 + i*42
    s.t(172, y0+9, mk, 16, col, "middle", "700")
    for j, fx in enumerate(fxs):
        seg(186, y0 + j*17, [("= " + fx, NAVY, "400")], 11, 6.05)
    s.rect(920, y0-8, 64, 24, col, None, 12)
    s.t(952, y0+9, res, 13, "#FFFFFF", "middle", "700")
    s.t(994, y0+3, note[0], 11.5, col, weight="700")
    s.t(994, y0+17, note[1], 11.5, col)
s.t(60, 650, "Several OR criteria: add them up, then test the total with > 0.", 18, weight="700")
s.save(sys.argv[1])
