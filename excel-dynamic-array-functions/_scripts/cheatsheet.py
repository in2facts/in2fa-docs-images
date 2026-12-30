import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; RED = "#C0392B"; GREEN = "#217346"
s = Svg(1200, 680, "Reading the cheat sheet: syntax notation, the spill operator, the ignore argument of TOROW and TOCOL, and the sort_order argument")
s.header("Appendix", "Excel dynamic array functions", "Reading the cheat sheet", 0,
         "Four conventions that come back on every line of the cheat sheet.")
def card(x, y, w, h, n, title, sub):
    s.rect(x, y, w, h, CARD, LIGHT)
    s.num(x+24, y+26, n, 12)
    s.t(x+46, y+32, title, 17, weight="700")
    s.t(x+46+len(title)*8.6+12, y+32, sub, 13, GREY)
def cell(x, y, w, h, txt="", fill=CARD, color=NAVY, mono=False, weight="400", it=False, stroke=LIGHT):
    s.rect(x, y, w, h, fill, stroke)
    if txt: s.t(x+8, y+h/2+5, txt, 13, color, weight=weight, font=MONO if mono else None, style="italic" if it else "normal")
X1, X2, W = 60, 610, 530
Y1, Y2, H = 166, 386, 206
# ---- 1 syntax ----
card(X1, Y1, W, H, 1, "Syntax notation", "how arguments are written")
sx, sy = X1+30, Y1+92
segs = [("LET(", NAVY, "700"), (" name1, value1,", NAVY, "700"), (" [name2, value2,", GREY, "400"), (" ...", ORANGE, "700"), ("],", GREY, "400"), (" calculation", NAVY, "700"), (" )", NAVY, "700")]
CW = 8.25
x = sx; pos = []
for txt, col, wt in segs:
    s.t(x, sy, txt, 15, col, weight=wt, font=MONO)
    pos.append((x, x+len(txt)*CW)); x += len(txt)*CW
def brace(a, b, label, sub, col):
    a += 6; b -= 4; y = sy+14
    s.add(f'<path d="M{a} {y} v6 H{b} v-6" fill="none" stroke="{col}" stroke-width="1.6"/>')
    m = (a+b)/2
    s.t(m, y+30, label, 13, col, "middle", "700"); s.t(m, y+48, sub, 12, GREY, "middle")
brace(pos[0][0]-4, pos[0][1]+2, "function", "with (", NAVY)
brace(*pos[1], "required", "name + value", NAVY)
brace(*pos[2], "[optional]", "may be skipped", GREY)
brace(pos[3][0]+2, pos[3][1]+6, "...", "repeat", ORANGE)
brace(*pos[5], "required", "last = the result", NAVY)
s.t(X1+30, Y1+H-20, "Skip an optional argument in the middle by leaving it empty: ( a, b, , 1 )", 12, GREY)
# ---- 2 spill operator ----
card(X2, Y1, W, H, 2, "The spill operator #", "the whole spill range")
gx, gy = X2+30, Y1+56
cols = ["A", "B", "C"]
for i, c in enumerate(cols): cell(gx+28+i*80, gy, 80, 20, "", "#EDEDED"); s.t(gx+28+i*80+48, gy+15, c, 11, GREY, "middle")
vals = ["Desk", "Laptop", "Mouse", "Phone"]
for r in range(5):
    cell(gx, gy+20+r*24, 28, 24, "", "#EDEDED"); s.t(gx+14, gy+37+r*24, str(9+r), 11, GREY, "middle")
    for i in range(3):
        if i == 1 and r < 4:
            cell(gx+28+i*80, gy+20+r*24, 80, 24, vals[r], HL if r == 0 else CARD)
        else: cell(gx+28+i*80, gy+20+r*24, 80, 24)
s.rect(gx+108, gy+20, 80, 96, "none", SPILL, 0, 2)
s.t(gx+28+80*3+30, gy+40, "formula in B9:", 12, GREY)
s.t(gx+28+80*3+30, gy+58, "= SORT( UNIQUE(", 12, NAVY, font=MONO)
s.t(gx+28+80*3+30, gy+74, "  tblSales[Product] ) )", 12, NAVY, font=MONO)
s.t(gx+28+80*3+30, gy+102, "B9#", 16, SPILL, weight="700", font=MONO)
s.t(gx+28+80*3+68, gy+102, "= B9:B12 today,", 12, GREY)
s.t(gx+28+80*3+30, gy+120, "grows and shrinks with the data", 12, GREY)
# ---- 3 ignore ----
card(X1, Y2, W, H, 3, "ignore", "TOROW and TOCOL")
src = [("Laptop", ""), ("", "blank"), ("Mouse", ""), ("#N/A", "err"), ("Desk", "")]
res = {0: [("Laptop",""),("0","zero"),("Mouse",""),("#N/A","err"),("Desk","")],
       1: [("Laptop",""),("Mouse",""),("#N/A","err"),("Desk","")],
       2: [("Laptop",""),("0","zero"),("Mouse",""),("Desk","")],
       3: [("Laptop",""),("Mouse",""),("Desk","")]}
labels = {0: "keep all", 1: "no blanks", 2: "no errors", 3: "neither"}
cx0, ry, cw, rh = X1+30, Y2+66, 76, 22
s.t(cx0, ry-10, "source", 12, GREY, weight="700")
def vcell(x, y, v, k):
    if k == "err": cell(x, y, cw, rh, v, CARD, RED, True, "700")
    elif k == "zero": cell(x, y, cw, rh, v, CARD, FADE, it=True)
    elif k == "blank": cell(x, y, cw, rh)
    else: cell(x, y, cw, rh, v)
for r, (v, k) in enumerate(src): vcell(cx0, ry+r*rh, v, k)
s.add(f'<path d="M{cx0+cw+6} {ry+55} H{cx0+cw+22}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
for i in range(4):
    x = cx0+cw+34+i*(cw+16)
    s.rect(x+cw/2-11, ry-26, 22, 20, ORANGE if i == 3 else BLUE, None, 10)
    s.t(x+cw/2, ry-11, str(i), 13, "#FFFFFF" if i == 3 else NAVY, "middle", "700")
    for r, (v, k) in enumerate(res[i]): vcell(x, ry+r*rh, v, k)
    s.rect(x, ry, cw, len(res[i])*rh, "none", SPILL, 0, 1.4)
    s.t(x+cw/2, ry+5*rh+18, labels[i], 12, GREY, "middle")
# ---- 4 sort_order ----
card(X2, Y2, W, H, 4, "sort_order", "SORT, GROUPBY and PIVOTBY")
hx, hy = X2+30, Y2+64
heads = [("Region", "row field"), ("Revenue", "value field"), ("Bonus", "value field")]
for i, (h, sub) in enumerate(heads):
    x = hx + i*110
    s.num(x+12, hy, i+1, 11)
    cell(x, hy+16, 110, 26, h, NAVY, "#FFFFFF", weight="700", stroke=NAVY)
    s.t(x+55, hy+60, sub, 11, GREY, "middle")
rules = [("2", "Revenue ascending, low to high", False), ("-2", "Revenue descending, high to low", True)]
for j, (code, txt, hl) in enumerate(rules):
    y = hy + 86 + j*30
    if hl: s.rect(hx-8, y-19, 470, 28, HL, None, 4)
    s.t(hx, y, code, 15, ORANGE if hl else NAVY, weight="700", font=MONO)
    s.t(hx+40, y, txt, 13, NAVY)
s.t(hx+360, hy+30, "field number:", 12, GREY)
s.t(hx+360, hy+48, "count the result", 12, GREY)
s.t(hx+360, hy+66, "columns from the left", 12, GREY)
s.t(hx+40, hy+86+30+24, "a minus sign turns the field’s sort around", 12, GREY)
s.t(60, 650, "Know these four, and every line of the cheat sheet reads at a glance.", 18, weight="700")
s.save(sys.argv[1])
