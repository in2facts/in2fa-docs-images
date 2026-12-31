import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
C1, C2, C3 = BLUE, HL, "#E3F1E8"
LAMC, LAMT = ORANGE, "#B5601F"
s = Svg(1200, 680, "Part 4, Custom functions and reporting: LAMBDA, recursion and REDUCE for your own calculations, GROUPBY and PIVOTBY for reports without a PivotTable, applied in the integration case study")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "Part 4: Custom functions &amp; reporting", 0,
         "Define your own functions, and build summaries and cross-tables with formulas only.")
def pill(x, y, kind):
    txt, fill, w = {"T": ("T", BLUE, 22), "S": ("S", HL, 22), "TS": ("T/S", "#E3E3E3", 34)}[kind]
    s.rect(x - w, y - 14, w, 19, fill, None, 9.5)
    s.t(x - w/2, y, txt, 12, NAVY, "middle", "700")
def card(x, y, w, h, n, title, sub):
    s.rect(x, y, w, h, CARD, LIGHT)
    s.num(x+26, y+30, n, 12)
    s.t(x+48, y+36, title, 18, weight="700")
    s.t(x+24, y+62, sub, 13, GREY)
def cell(x, y, w, h, txt="", fill=CARD, color=NAVY, size=12, mono=True, anchor="middle", weight="400"):
    s.rect(x, y, w, h, fill, "#B9BABA", 0, 0.8)
    if txt != "":
        tx = x+w/2 if anchor == "middle" else (x+6 if anchor == "start" else x+w-6)
        s.t(tx, y+h/2+4.5, txt, size, color, anchor, weight, font=MONO if mono else None)
def arrow(x1, y1, x2, y2):
    s.add(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
def fn_head(x, y, w, name, desc, kind):
    s.t(x, y, name, 16, NAVY, weight="700", font=MONO)
    pill(x+w, y-1, kind)
    s.t(x, y+20, desc, 12, GREY)
def code(x, y, lines):
    for i, l in enumerate(lines): s.t(x, y+i*15, l, 11.5, NAVY, font=MONO)
Y, H = 172, 300
GY, CY = Y+140, Y+258
# ---------- 1 own functions ----------
X1, W1 = 60, 595
card(X1, Y, W1, H, 1, "Your own functions", "calculations you define once and reuse")
a = X1+24
fn_head(a, Y+100, 170, "LAMBDA", "a named, reusable function", "TS")
bx, by = a+76, GY+12
s.add(f'<path d="M{bx} {by} l-8 -8 M{bx+88} {by} l8 -8" stroke="{LAMC}" stroke-width="1.6" stroke-linecap="round"/>')
s.rect(bx, by, 88, 30, HL, LAMC, 2, 1.6)
s.t(bx+44, by+20, "revenue", 13, LAMT, "middle", "700", font=MONO)
s.rect(a, by+5, 50, 20, CARD, LAMC, 10, 1.2); s.t(a+25, by+19, "12000", 11.5, NAVY, "middle", font=MONO)
arrow(a+53, by+15, bx-6, by+15)
s.t(a, GY+78, "Bonus( 12000 )", 13, NAVY, weight="700", font=MONO)
s.t(a+122, GY+78, "→ 600", 13, GREEN, weight="700")
code(a, CY, ["Bonus = LAMBDA( revenue,", "  revenue * 0.05 )"])
s.add(f'<path d="M{X1+206} {Y+84} V{Y+H-16}" stroke="{LIGHT}" stroke-width="1" stroke-dasharray="4 4"/>')
m = X1+218
fn_head(m, Y+100, 172, "Recursion", "a LAMBDA that calls itself", "S")
steps = [("River!@#", "!"), ("River@#", "@"), ("River#", "#"), ("River", None)]
for r, (txt, ch) in enumerate(steps):
    y = GY + 4 + r*20
    x = m
    for c_ in txt:
        hit = c_ == ch
        s.t(x, y, c_.replace("&", "&amp;"), 12, ORANGE if hit else (GREEN if ch is None else NAVY), weight="700" if (hit or ch is None) else "400", font=MONO)
        x += 6.6
    s.t(m+64, y, f"remove {ch}" if ch else 'nothing left: stop', 11, GREY if ch else GREEN, weight="400" if ch else "700")
s.add(f'<path d="M{m+166} {GY+8} C{m+180} {GY+20} {m+180} {GY+52} {m+168} {GY+62}" fill="none" stroke="{LAMC}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(m+150, GY+90, "calls itself", 11, LAMT, "end", "700")
code(m, CY, ['IF( chars = "", text,', "  REPLACECHARS( … ) )"])
s.add(f'<path d="M{X1+402} {Y+84} V{Y+H-16}" stroke="{LIGHT}" stroke-width="1" stroke-dasharray="4 4"/>')
b = X1+414
fn_head(b, Y+100, 168, "REDUCE", "an array to one final value", "S")
s.t(b+17, GY-4, "A", 11, GREY, "middle", "700", font=MONO)
for r, v in enumerate([5, 3, 4]): cell(b, GY+2+r*24, 34, 24, str(v), size=13)
for r, t_ in enumerate(["0 + 5", "5 + 3", "8 + 4"]): s.t(b+42, GY+18+r*24, t_, 11, GREY, font=MONO)
arrow(b+80, GY+38, b+106, GY+38)
cell(b+112, GY+24, 50, 30, "12", HL, NAVY, 15, weight="700")
s.rect(b+112, GY+24, 50, 30, "none", LAMC, 0, 1.6)
code(b, CY, ["REDUCE( 0, A,", "  LAMBDA( a, x, a + x ) )"])
# ---------- 2 reports ----------
X2, W2 = 675, 465
card(X2, Y, W2, H, 2, "Reports without a PivotTable", "summaries and cross-tables from one formula")
c = X2+24
fn_head(c, Y+100, 180, "GROUPBY", "group and aggregate", "T")
cell(c, GY, 70, 18, "Region", NAVY, "#FFFFFF", 11, False, "start", "700")
cell(c+70, GY, 70, 18, "Revenue", NAVY, "#FFFFFF", 11, False, "end", "700")
for r, (rg, v) in enumerate([("East", "9,660"), ("North", "14,910"), ("South", "8,515"), ("West", "6,070")]):
    cell(c, GY+18+r*18, 70, 18, rg, C1, NAVY, 11, False, "start")
    cell(c+70, GY+18+r*18, 70, 18, v, CARD, NAVY, 11, True, "end")
s.rect(c, GY+18, 140, 72, "none", SPILL, 0, 1.6)
code(c, CY, ["GROUPBY( tblData[Region],", "  tblData[Revenue], SUM )"])
s.add(f'<path d="M{X2+222} {Y+84} V{Y+H-16}" stroke="{LIGHT}" stroke-width="1" stroke-dasharray="4 4"/>')
d = X2+236
fn_head(d, Y+100, 200, "PIVOTBY", "rows × columns, with totals", "T")
for r in range(5):
    for k in range(5):
        tot = r == 4 or k == 4
        f = NAVY if (r == 0 and k > 0) else (C1 if (k == 0 and r > 0) else ("#EDEDED" if tot else CARD))
        if r == 0 and k == 0: f = CARD
        cell(d+k*30, GY+r*18, 30, 18, "", f)
s.rect(d, GY, 150, 90, "none", SPILL, 0, 1.6)
s.t(d+158, GY+13, "columns", 11, GREY); s.t(d+158, GY+49, "rows", 11, GREY); s.t(d+158, GY+85, "totals", 11, GREY)
code(d, CY, ["PIVOTBY( tblData[Region],", "  tblData[Product],", "  tblData[Revenue], SUM )"])
LY = 146
pill(1140, LY, "T"); s.t(1112, LY, "TABLE", 11, GREY, "end")
pill(1070, LY, "S"); s.t(1042, LY, "SCALAR VALUE", 11, GREY, "end")
pill(948, LY, "TS"); s.t(908, LY, "TABLE or SCALAR VALUE", 11, GREY, "end")
arrow(X1+W1+3, Y+H/2, X2-5, Y+H/2)
# ---------- case study ----------
SY = 492
s.rect(60, SY, 1080, 104, CARD, LIGHT)
s.t(84, SY+30, "Case study: the sales report", 16, weight="700")
s.t(84, SY+52, "raw transactions become a self-refreshing report", 13, GREY)
s.t(84, SY+70, "by region, with a bonus calculated by LAMBDA", 13, GREY)
s.t(84, SY+90, "4 exercises: Assignment, Data, Solution", 12, NAVY, weight="700")
tx = 470
for r in range(5):
    for k in range(4):
        cell(tx+k*16, SY+18+r*12, 16, 12, "", NAVY if r == 0 else CARD)
s.t(tx+32, SY+94, "tblData", 10, GREY, "middle", font=MONO)
arrow(tx+76, SY+48, tx+236, SY+48)
s.t(tx+156, SY+30, "FILTER · SORT · HSTACK", 10.5, GREY, "middle", font=MONO)
s.t(tx+156, SY+68, "Bonus · GROUPBY", 10.5, LAMT, "middle", "700", font=MONO)
rx = tx+248
for k, (h, w) in enumerate([("Region", 80), ("Total revenue", 104), ("Total bonus", 96)]):
    x = rx + sum([80, 104, 96][:k])
    cell(x, SY+12, w, 16, h, NAVY, "#FFFFFF", 10.5, False, "start" if k == 0 else "end", "700")
    for r, row in enumerate([("North", "14,910", "745.50"), ("East", "9,660", "483.00"), ("South", "8,515", "425.75"), ("West", "6,070", "303.50")]):
        cell(x, SY+28+r*16, w, 16, row[k], C1 if k == 0 else (HL if k == 2 else CARD), NAVY, 10.5, k > 0, "start" if k == 0 else "end")
s.rect(rx, SY+28, 280, 64, "none", SPILL, 0, 1.6)
s.t(60, 650, "Name your own logic with LAMBDA, then let GROUPBY and PIVOTBY build the report.", 18, weight="700")
s.save(sys.argv[1])
