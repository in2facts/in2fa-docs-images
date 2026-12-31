import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"
s = Svg(1200, 680, "Why the pre-selection was the whole problem: the multi-cell CSE formula {= col_1 * col_2} in a fixed selection; too few cells truncate silently, too many show #N/A, and grown source data is not picked up")
s.header("Fundamentals", "Excel dynamic array functions", "Why the pre-selection was the problem", 0,
         "A multi-cell CSE formula fills a fixed, pre-selected range: it never resizes itself.")
def cell(x, y, w, h, txt="", fill=CARD, color=NAVY, size=13, weight="400", italic=False):
    s.rect(x, y, w, h, fill, "#C4C5C5", 0, 0.8)
    if txt != "":
        s.t(x+w-8, y+h/2+4.5, txt, size, color, "end", weight, style="italic" if italic else "normal")
def card(x, y, w, h, n, title, sub, col):
    s.rect(x, y, w, h, CARD, LIGHT)
    s.rect(x, y, w, 5, col)
    s.num(x+26, y+32, n, 12)
    s.t(x+48, y+38, title, 18, weight="700")
    s.t(x+24, y+62, sub, 13, GREY)
RW, NW, CW, RH = 22, 58, 86, 24
def sheet(x, y, data, nrows, sel, results, ghost=None, newrow=None):
    """data: list of (a, b); sel: number of selected rows in C; results: dict row->(txt, kind)"""
    heads = ["", "A", "B", "C"]
    widths = [RW, NW, NW, CW]
    xx = x
    for k, w in enumerate(widths):
        s.rect(xx, y, w, 18, "#EDEDED", "#C4C5C5", 0, 0.8)
        if heads[k]: s.t(xx+w/2, y+13, heads[k], 11, GREY, "middle")
        xx += w
    for r in range(nrows):
        yy = y+18+r*RH
        s.rect(x, yy, RW, RH, "#EDEDED", "#C4C5C5", 0, 0.8); s.t(x+RW/2, yy+16, str(r+1), 11, GREY, "middle")
        a, b = data[r] if r < len(data) else ("", "")
        f = "#E3F1E8" if newrow == r else CARD
        cell(x+RW, yy, NW, RH, a, f); cell(x+RW+NW, yy, NW, RH, b, f)
        txt, kind = results.get(r, ("", ""))
        if kind == "ok": cell(x+RW+2*NW, yy, CW, RH, txt, HL)
        elif kind == "na": cell(x+RW+2*NW, yy, CW, RH, txt, CARD, RED, 13, "700")
        elif kind == "ghost":
            cell(x+RW+2*NW, yy, CW, RH)
            s.t(x+RW+2*NW+CW-8, yy+16, txt, 13, FADE, "end", style="italic")
        else: cell(x+RW+2*NW, yy, CW, RH)
    s.rect(x+RW+2*NW, y+18, CW, sel*RH, "none", ORANGE, 0, 2.4)
    s.rect(x+RW, y+18, 2*NW, len([d for d in data if d[0]])*RH, "none", SPILL, 0, 1.4)
Y, H = 172, 306
cards = [(60, "Too few cells", "C1:C2 selected for 3 results", RED),
         (430, "Too many cells", "C1:C5 selected for 3 results", RED),
         (800, "Source data grew", "a 4th row, the selection stays C1:C3", RED)]
W = 340
base = [("10", "20"), ("20", "20"), ("30", "20")]
for i, (x, t, sub, col) in enumerate(cards):
    card(x, Y, W, H, i+1, t, sub, ORANGE)
    s.t(x+24, Y+92, "{= col_1 * col_2}", 14, NAVY, weight="700", font=MONO)
sx = lambda x: x+24
# 1 too few
x = 60
sheet(sx(x), Y+106, base, 5, 2, {0: ("200", "ok"), 1: ("400", "ok"), 2: ("600", "ghost")})
s.t(x+24, Y+H-40, "600 is never shown,", 13, RED, weight="700")
s.t(x+24, Y+H-22, "and no error warns you", 13, GREY)
# 2 too many
x = 430
sheet(sx(x), Y+106, base, 5, 5, {0: ("200", "ok"), 1: ("400", "ok"), 2: ("600", "ok"), 3: ("#N/A", "na"), 4: ("#N/A", "na")})
s.t(x+24, Y+H-40, "#N/A in the extra cells:", 13, RED, weight="700")
s.t(x+24, Y+H-22, "nothing left in the array to fill them", 13, GREY)
# 3 grew
x = 800
sheet(sx(x), Y+106, base + [("40", "20")], 5, 3, {0: ("200", "ok"), 1: ("400", "ok"), 2: ("600", "ok"), 3: ("800 ?", "ghost")}, newrow=3)
s.t(x+24, Y+H-40, "row 4 is not calculated:", 13, RED, weight="700")
s.t(x+24, Y+H-22, "reselect C1:C4 and press CSE again", 13, GREY)
# legend notes to the right of sheets
for x in (60, 430, 800):
    lx = sx(x)+RW+2*NW+CW+12
    s.rect(lx, Y+128, 14, 14, "none", ORANGE, 0, 2.4); s.t(lx+20, Y+140, "pre-", 11, GREY); s.t(lx+20, Y+154, "selected", 11, GREY)
# ---------- modern ----------
SY = 496
s.rect(60, SY, 1080, 100, CARD, LIGHT)
s.rect(60, SY, 5, 100, GREEN)
s.t(84, SY+32, "With a dynamic array", 16, weight="700")
s.t(84, SY+54, "= col_1 * col_2", 14, NAVY, weight="700", font=MONO)
s.t(84, SY+78, "entered with Enter in C1 only: it spills to exactly the size the result needs", 13, GREY)
mx = 760
for r, (v, new) in enumerate([("200", False), ("400", False), ("600", False), ("800", True)]):
    s.rect(mx, SY+14+r*18, 70, 18, "#E3F1E8" if new else HL, "#C4C5C5", 0, 0.8)
    s.t(mx+62, SY+27+r*18, v, 12, NAVY, "end")
s.rect(mx, SY+14, 70, 72, "none", SPILL, 0, 2)
s.t(mx+84, SY+32, "C1# grows to C4", 13, SPILL, weight="700")
s.t(mx+84, SY+50, "when the 4th row arrives,", 12, GREY)
s.t(mx+84, SY+66, "no reselecting, no #N/A", 12, GREY)
s.t(60, 650, "A CSE range is fixed in advance; a dynamic array spills to exactly the size it needs.", 18, weight="700")
s.save(sys.argv[1])
