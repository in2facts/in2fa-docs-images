import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"
LETBG = "#E1ECF6"
s = Svg(1200, 680, "Part 1, Fundamentals: spill basics, the four everyday functions UNIQUE, SORT, SORTBY and FILTER, closed by LET, applied in the top-list case study")
s.header("Fundamentals", "Excel dynamic array functions", "Part 1: Fundamentals", 0,
         "Spill basics first, then four everyday functions to query data, closed by LET.")
def pill(x, y, kind):
    txt, fill, w = {"T": ("T", BLUE, 22), "TS": ("T/S", "#E3E3E3", 34)}[kind]
    s.rect(x - w, y - 14, w, 19, fill, None, 9.5)
    s.t(x - w/2, y, txt, 12, NAVY, "middle", "700")
def card(x, y, w, h, n, title, sub):
    s.rect(x, y, w, h, CARD, LIGHT)
    s.num(x+26, y+30, n, 12)
    s.t(x+48, y+36, title, 18, weight="700")
    s.t(x+24, y+62, sub, 13, GREY)
def flow(x1, x2, y):
    s.add(f'<path d="M{x1} {y} H{x2}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
Y, H = 172, 300
# ---------- 1 fundamentals ----------
X1, W1 = 60, 340
card(X1, Y, W1, H, 1, "The fundamentals", "how a dynamic array behaves")
gx, gy = X1+24, Y+82
for r in range(4):
    for c in range(2):
        s.rect(gx+c*56, gy+r*22, 56, 22, HL if (r == 0 and c == 0) else CARD, LIGHT)
s.rect(gx, gy, 112, 66, "none", SPILL, 0, 2)
s.t(gx+28, gy+15, "B9", 11, NAVY, "middle", "700", font=MONO)
s.t(gx+128, gy+16, "spill", 14, SPILL, weight="700")
s.t(gx+128, gy+34, "one formula fills", 12, GREY)
s.t(gx+128, gy+50, "as many cells as needed", 12, GREY)
rows = [("Ctrl+Shift+Enter", "the legacy formulas it replaces"),
        ("B9#", "the whole, current spill range"),
        ("@", "implicit intersection: one value")]
for i, (k, v) in enumerate(rows):
    y = Y+186+i*24
    s.t(X1+24, y, k, 13, SPILL if k == "B9#" else NAVY, weight="700", font=MONO)
    s.t(X1+24+len(k)*7.4+10, y, v, 12, GREY)
errs = ["#SPILL!", "#REF!", "#N/A", "#CALC!"]
ex = X1+24
for e in errs:
    w = len(e)*7.4+16
    s.rect(ex, Y+H-38, w, 22, CARD, RED, 11, 1.2)
    s.t(ex+w/2, Y+H-23, e, 12, RED, "middle", "700", font=MONO)
    ex += w+8
# ---------- 2 four functions ----------
X2, W2 = 430, 400
card(X2, Y, W2, H, 2, "Four everyday functions", "query data without helper columns")
fns = [("UNIQUE", "distinct values or rows"),
       ("SORT", "sort on one or more columns"),
       ("SORTBY", "sort by another, linked array"),
       ("FILTER", "only the rows that meet conditions")]
for i, (f, d) in enumerate(fns):
    y = Y+104+i*42
    if i % 2 == 0: s.rect(X2+20, y-24, W2-40, 38, "#FAFAFA")
    s.t(X2+34, y, f, 15, NAVY, weight="700", font=MONO)
    s.t(X2+126, y, d, 13, NAVY)
    pill(X2+W2-32, y-1, "T")
pill(X2+W2-24, Y+H-24, "T")
s.t(X2+W2-64, Y+H-24, "returns a TABLE (spills)", 11, GREY, "end")
# ---------- 3 LET ----------
X3, W3 = 860, 280
card(X3, Y, W3, H, 3, "LET", "closes the part")
s.t(X3+24, Y+98, "names an intermediate result", 13, NAVY)
s.t(X3+24, Y+116, "inside one formula", 13, NAVY)
cx, cy = X3+40, Y+142
for i in range(3):
    s.rect(cx, cy+i*15, 46, 15, LETBG if i == 0 else CARD, SPILL, 0, 1.2)
s.add(f'<path d="M{cx+46} {cy+22} C{cx+62} {cy+22} {cx+64} {cy+34} {cx+80} {cy+34}" fill="none" stroke="{GREY}" stroke-width="1.4"/>')
tx, ty = cx+80, cy+22
s.add(f'<path d="M{tx} {ty+12} L{tx+12} {ty} H{tx+64} V{ty+24} H{tx+12} Z" fill="{LETBG}" stroke="{SPILL}" stroke-width="1.6" stroke-linejoin="round"/>')
s.add(f'<circle cx="{tx+10}" cy="{ty+12}" r="2.5" fill="{CARD}" stroke="{SPILL}" stroke-width="1.2"/>')
s.t(tx+40, ty+17, "rev", 14, SPILL, "middle", "700", font=MONO)
s.t(X3+24, Y+228, "calculated once, reused", 13, NAVY, weight="700")
s.t(X3+24, Y+246, "shorter, faster, easier to read", 12, GREY)
pill(X3+W3-24, Y+H-24, "TS")
s.t(X3+W3-64, Y+H-24, "TABLE or SCALAR VALUE", 11, GREY, "end")
flow(X1+W1+4, X2-6, Y+H/2)
flow(X2+W2+4, X3-6, Y+H/2)
# ---------- case study strip ----------
SY = 492
s.rect(60, SY, 1080, 104, CARD, LIGHT)
s.t(84, SY+30, "Case study: the top-list", 16, weight="700")
s.t(84, SY+52, "a raw transaction list becomes a dynamic,", 13, GREY)
s.t(84, SY+70, "filtered and sorted top-list, without helper columns", 13, GREY)
# raw list
rx, ry = 520, SY+18
for r in range(5):
    for c in range(5):
        s.rect(rx+c*26, ry+r*14, 26, 14, NAVY if r == 0 else CARD, LIGHT)
s.t(rx+65, SY+96, "tblSales", 11, GREY, "middle", font=MONO)
flow(rx+142, rx+232, ry+35)
s.t(rx+187, ry+28, "FILTER, SORT", 11, GREY, "middle", font=MONO)
# top list
tx2 = rx+244
for r in range(4):
    for c in range(3):
        s.rect(tx2+c*30, ry+7+r*14, 30, 14, NAVY if r == 0 else (HL if r == 1 else CARD), LIGHT)
s.rect(tx2, ry+21, 90, 42, "none", SPILL, 0, 2)
s.t(tx2+45, SY+96, "top-list (spills)", 11, GREY, "middle")
s.t(1116, SY+44, "11 exercises", 14, NAVY, "end", "700")
s.t(1116, SY+64, "Assignment, Transactions", 12, GREY, "end")
s.t(1116, SY+80, "and Solution sheets", 12, GREY, "end")
s.t(60, 650, "Master the spill, query with four functions, and name what you reuse with LET.", 18, weight="700")
s.save(sys.argv[1])
