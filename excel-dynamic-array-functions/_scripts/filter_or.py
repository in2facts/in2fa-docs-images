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
FY = 196
s.rect(60, FY, 1080, 96, CARD, LIGHT)
s.t(84, FY+26, "The pattern", 13, GREY, weight="700")
cw = 11.55
x0 = 84
parts = [("( ", NAVY, "400"), ("--( criteria 1 )", SPILL, "700"), (" + ", ORANGE, "700"), ("--( criteria 2 )", GREEN, "700"), (" )", NAVY, "400"), (" > 0", ORANGE, "700")]
x = x0; P = []
for txt, col, wt in parts:
    P.append((x, x+len(txt)*cw)); s.t(x, FY+56, txt, 21, col, weight=wt, font=MONO); x += len(txt)*cw
notes = [(1, "1 or 0", SPILL), (3, "1 or 0", GREEN), (2, "adds: 0, 1 or 2", ORANGE), (5, "TRUE or FALSE", ORANGE)]
for k, t, col in notes:
    a, b = P[k]
    s.t((a+b)/2, FY+80, t, 12, col, "middle", "700")
s.t(700, FY+30, "applied: Region North or Product Laptop", 12, GREY)
seg(700, FY+52, [('= FILTER( tblSales,', NAVY, "400")], 12.5, 6.9)
seg(700, FY+70, [('  ( --( tblSales[Region] = "North" )', NAVY, "400")], 12.5, 6.9)
seg(700, FY+88, [('  + --( tblSales[Product] = "Laptop" ) ) > 0 )', NAVY, "400")], 12.5, 6.9)
# ---------- evaluation table ----------
TY = 308
s.rect(60, TY, 1080, 218, CARD, LIGHT)
cols = [("Salesperson", 104, None), ("Region", 74, None), ("Product", 84, None),
        ('--( Region = "North" )', 176, C1), ('--( Product = "Laptop" )', 190, C2),
        ("matches", 84, HL), ("> 0", 84, HL), ("kept", 76, None)]
rows = [("Anke", "North", "Laptop"), ("Bram", "South", "Monitor"), ("Carla", "North", "Monitor"),
        ("Femke", "West", "Laptop"), ("Els", "North", "Laptop")]
tx, ty, rh = 84, TY+20, 28
x = tx
for name, w, f in cols:
    s.rect(x, ty, w, rh, NAVY, "#C4C5C5", 0, 0.8)
    mono = name.startswith("--") or name == "> 0"
    s.t(x+w/2, ty+18, name, 11.5 if mono else 12, "#FFFFFF", "middle", "700", font=MONO if mono else None)
    x += w
for r, (n, rg, pr) in enumerate(rows):
    y = ty + rh*(r+1)
    c1 = 1 if rg == "North" else 0
    c2 = 1 if pr == "Laptop" else 0
    m = c1 + c2
    vals = [n, rg, pr, str(c1), str(c2), str(m), "TRUE" if m > 0 else "FALSE", "✓" if m > 0 else ""]
    x = tx
    for k, ((name, w, f), v) in enumerate(zip(cols, vals)):
        fill = f if (f and k in (3, 4) and v == "1") else (HL if (k == 5 and m == 2) else CARD)
        s.rect(x, y, w, rh, fill, "#C4C5C5", 0, 0.8)
        if k < 3:
            s.t(x+8, y+19, v, 13, NAVY)
        elif k == 6:
            s.t(x+w/2, y+19, v, 12.5, GREEN if m else RED, "middle", "700", font=MONO)
        elif k == 7:
            s.t(x+w/2, y+20, v, 16, GREEN, "middle", "700")
        else:
            s.t(x+w/2, y+19, v, 14, NAVY if v != "0" else FADE, "middle", "700" if v != "0" else "400", font=MONO)
        x += w
    if m == 2:
        mx = tx + sum(w for _, w, _ in cols[:5])
        s.rect(mx, y, 84, rh, "none", ORANGE, 0, 2)
# note on 2
nx = tx + sum(w for _, w, _ in cols) + 16
s.t(nx, ty+rh*1+19, "both match:", 12, ORANGE, weight="700")
s.t(nx, ty+rh*1+35, "2, not 1", 12, ORANGE, weight="700")
s.t(nx, ty+rh*5+19, "both match", 12, ORANGE, weight="700")
s.t(tx, TY+206, "-- turns each TRUE / FALSE into 1 / 0, + counts the matches, > 0 turns the count back into TRUE / FALSE.", 12, GREY)
# ---------- why ----------
SY = 538
s.rect(60, SY, 1080, 72, CARD, LIGHT)
s.rect(60, SY, 5, 72, ORANGE)
s.t(84, SY+28, "Why > 0?", 16, weight="700")
s.t(180, SY+28, "Overlapping criteria give 2 (or more) on rows that match several of them.", 13, NAVY)
s.t(180, SY+48, "> 0 brings every count back to one clean TRUE or FALSE per row, however many OR criteria you add.", 13, GREY)
s.t(180, SY+64, "FILTER alone keeps any non-zero row anyway, but summing the include array to count rows would count the 2s twice.", 13, GREY)
s.t(60, 650, "Several OR criteria: add them up, then test the total with > 0.", 18, weight="700")
s.save(sys.argv[1])
