import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
s = Svg(1200, 680, "Excel dynamic array functions: one formula spills its results; the training covers twenty functions in four parts; you take home the labs workbook, a cheat sheet, a practice template and a bonus lab")
s.header("Introduction", "Excel dynamic array functions", "From formula to function", 0,
         "One formula that spills, twenty functions in four parts, and everything to keep practicing afterwards.")
def cell(x, y, w, h, txt="", fill=CARD, color=NAVY, size=12, mono=False, anchor="start", weight="400"):
    s.rect(x, y, w, h, fill, "#C4C5C5", 0, 0.8)
    if txt:
        tx = x+6 if anchor == "start" else x+w/2
        s.t(tx, y+h/2+4.5, txt, size, color, anchor, weight, font=MONO if mono else None)
Y, H = 172, 300
# ---------- left: the spill ----------
X1, W1 = 60, 360
s.rect(X1, Y, W1, H, CARD, LIGHT)
s.t(X1+24, Y+36, "One formula, spilled", 18, weight="700")
s.t(X1+24, Y+58, "as many cells as it needs, automatically", 13, GREY)
fx, fy = X1+24, Y+76
s.rect(fx, fy, W1-48, 26, "#F6F6F6", LIGHT)
s.t(fx+8, fy+18, "fx", 12, GREY, style="italic")
s.t(fx+28, fy+18, "= SORT( UNIQUE( tblSales[Product] ) )", 12, NAVY, font=MONO)
gx, gy = fx, fy+36
cw = [26, 40, 130]
heads = ["", "A", "B"]
x = gx
for k, w in enumerate(cw):
    cell(x, gy, w, 18, heads[k], "#EDEDED", GREY, 10, anchor="middle"); x += w
vals = ["Docking Station", "Keyboard", "Laptop", "Monitor", "Webcam"]
for r in range(6):
    y = gy+18+r*20
    x = gx
    cell(x, y, 26, 20, str(r+1), "#EDEDED", GREY, 10, anchor="middle"); x += 26
    cell(x, y, 40, 20); x += 40
    if 1 <= r <= 5:
        cell(x, y, 130, 20, vals[r-1], HL if r == 1 else CARD)
    else:
        cell(x, y, 130, 20)
    x += 130
s.rect(gx+66, gy+38, 130, 100, "none", SPILL, 0, 2)
s.t(gx+206, gy+52, "B2 holds the", 11, GREY); s.t(gx+206, gy+66, "only formula", 11, GREY)
s.t(gx+206, gy+122, "B2# = B2:B6", 11, SPILL, weight="700", font=MONO)
for i, t in enumerate(["no Ctrl+Shift+Enter", "no helper columns", "grows with the data"]):
    yy = Y+H-30 + (i // 2)*19
    xx = X1+24 + (i % 2)*150
    s.add(f'<path d="M{xx} {yy-6} l4 4 l7 -9" fill="none" stroke="{ORANGE}" stroke-width="2.2"/>')
    s.t(xx+15, yy, t, 12, NAVY)
# ---------- right: four parts ----------
parts = [("Filtering", "&amp; sorting", ["UNIQUE", "SORT", "SORTBY", "FILTER", "LET"]),
         ("Reshaping", "&amp; combining", ["VSTACK", "HSTACK", "TRIMRANGE", "CHOOSECOLS", "CHOOSEROWS", "TOROW", "TOCOL"]),
         ("Text processing", "&amp; iteration", ["TEXTSPLIT", "MAP", "SCAN", "MAKEARRAY"]),
         ("Custom functions", "&amp; reporting", ["LAMBDA", "REDUCE", "GROUPBY", "PIVOTBY"])]
PX, PW = 440, 700
s.rect(PX, Y, PW, H, CARD, LIGHT)
CWD = (PW-40-30)/4
for i, (a, b, fns) in enumerate(parts):
    x = PX+20+i*(CWD+10)
    s.rect(x, Y+18, CWD, 58, NAVY, None, 4)
    s.t(x+12, Y+36, f"Part {i+1}", 11, ORANGE, weight="700")
    s.t(x+12, Y+53, a, 13, "#FFFFFF", weight="700")
    s.t(x+12, Y+69, b, 13, "#FFFFFF")
    for j, f in enumerate(fns):
        y = Y+88+j*26
        s.rect(x, y, CWD, 22, BLUE if f != "LET" else "#E1ECF6", None, 4)
        s.t(x+10, y+16, f, 13, NAVY, weight="700", font=MONO)
    s.t(x+CWD/2, Y+H-14, f"case study {i+1}", 11, GREY, "middle", style="italic")
    if i < 3:
        s.add(f'<path d="M{x+CWD+1} {Y+47} h8" stroke="{ORANGE}" stroke-width="1.6" marker-end="url(#ah)"/>')
# ---------- take home ----------
SY = 492
s.rect(60, SY, 1080, 104, CARD, LIGHT)
s.t(84, SY+30, "What you take home", 16, weight="700")
def ic_workbook(x, y):
    for r in range(4):
        for c in range(4):
            s.rect(x+c*9, y+r*8, 9, 8, NAVY if r == 0 else CARD, "#B9BABA", 0, 0.8)
    s.rect(x-1, y-1, 38, 34, "none", GREEN, 2, 1.6)
def ic_sheet(x, y):
    s.rect(x+4, y-2, 28, 36, CARD, NAVY, 2, 1.6)
    for k in range(4): s.rect(x+9, y+5+k*7, 18 if k % 2 == 0 else 12, 2.5, ORANGE if k == 0 else GREY)
def ic_template(x, y):
    for r in range(3):
        for c in range(3): s.rect(x+c*12, y+4+r*9, 12, 9, CARD, "#B9BABA", 0, 0.8)
    s.rect(x, y+4, 36, 27, "none", SPILL, 0, 1.6)
    s.t(x+18, y, "fx", 11, GREY, "middle", style="italic")
def ic_radar(x, y):
    cx, cy = x+18, y+16
    for rr in (6, 11, 16): s.add(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{LIGHT}" stroke-width="1"/>')
    pts = []
    for k, rr in enumerate([14, 9, 12, 7, 11]):
        ang = -math.pi/2 + k*2*math.pi/5
        pts.append(f"{cx+rr*math.cos(ang):.1f},{cy+rr*math.sin(ang):.1f}")
    s.add(f'<polygon points="{" ".join(pts)}" fill="{GREEN}" fill-opacity="0.35" stroke="{GREEN}" stroke-width="1.4"/>')
items = [(ic_workbook, "Labs workbook", "cases, assignments, solutions"),
         (ic_sheet, "Cheat sheet", "every function on one page"),
         (ic_template, "Practice template", "keep going on your own data"),
         (ic_radar, "Bonus lab", "a cell-less radar chart")]
for i, (ic, t1, t2) in enumerate(items):
    x = 84 + i*262
    ic(x, SY+50)
    s.t(x+50, SY+64, t1, 14, NAVY, weight="700")
    s.t(x+50, SY+82, t2, 12, GREY)
s.t(60, 650, "From formula to function: faster, more flexible and error-free working in Excel.", 18, weight="700")
s.save(sys.argv[1])
