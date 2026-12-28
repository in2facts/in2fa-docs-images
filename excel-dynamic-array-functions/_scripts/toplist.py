import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; HL = "#FDE9DC"
s = Svg(1200, 640, "The top-list: SORT( FILTER( ... ) ) keeps the deals above the threshold and ranks them")
s.header("Fundamentals", "Excel dynamic array functions", "The top-list: FILTER inside SORT", 0,
         "One formula keeps the significant deals and ranks them from largest to smallest, without a helper column.")
cols = [("Date", 92, "start"), ("Salesperson", 90, "start"), ("Revenue", 72, "end")]
TW = sum(w for _, w, _ in cols)
data = [("05-Jan-2026", "Anke", "Laptop", 2850), ("06-Jan-2026", "Bram", "Monitor", 1100), ("08-Jan-2026", "Carla", "Mouse", 500),
        ("12-Jan-2026", "Els", "Laptop", 1900), ("23-Jan-2026", "Femke", "Laptop", 3800), ("26-Jan-2026", "Anke", "Webcam", 900),
        ("06-Feb-2026", "Anke", "Laptop", 4750), ("12-Feb-2026", "Dirk", "Laptop", 2850), ("24-Feb-2026", "Els", "Laptop", 5700)]
T = 2500
HY, RH = 276, 26
fmt = lambda v: f"{v:,}"
def table(x, rows, mode, label, sub):
    s.t(x, HY-26, label, 14, weight="700"); s.t(x, HY-9, sub, 12, GREY)
    s.rect(x, HY, TW, RH, NAVY); cx = x
    for n, w, a in cols:
        s.t(cx+8 if a == "start" else cx+w-8, HY+18, n, 13, "#FFFFFF", a, "700"); cx += w
    for i, r in enumerate(rows):
        y = HY+RH+i*RH
        on = r[3] >= T
        style = ("keep" if on else "drop") if mode == "src" else "plain"
        s.rect(x, y, TW, RH, BG if mode == "mem" else CARD)
        cx = x
        for (n, w, a), v in zip(cols, (r[0], r[1], fmt(r[3]))):
            if n == "Revenue" and style == "keep": s.rect(cx, y, w, RH, HL)
            s.t(cx+8 if a == "start" else cx+w-8, y+18, v, 13, FADE if style == "drop" else NAVY, a, "700" if style == "keep" else "400")
            cx += w
        s.add(f'<line x1="{x}" y1="{y+RH}" x2="{x+TW}" y2="{y+RH}" stroke="{LIGHT}"/>')
    h = RH*(len(rows)+1)
    if mode == "mem":
        s.add(f'<rect x="{x}" y="{HY}" width="{TW}" height="{h}" fill="none" stroke="{GREY}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    else:
        s.rect(x, HY, TW, h, "none", SPILL if mode == "out" else LIGHT, 0, 1.6 if mode == "out" else 1)

# formula chip with the inner FILTER in orange
fx = 60
txt_a, txt_b, txt_c = "= SORT( ", "FILTER( tblSales, tblSales[Revenue] >= $C$2 )", ", 7, -1 )"
w = (len(txt_a+txt_b+txt_c))*8.2 + 20
s.rect(fx, 172, w, 30, BLUE, None, 4)
s.add(f'<text x="{fx+10}" y="192" font-size="14" font-family="{MONO}" fill="{NAVY}" xml:space="preserve">{txt_a}<tspan fill="#C2611F" font-weight="700">{txt_b}</tspan>{txt_c}</text>')
s.t(fx+w+16, 192, "inner FILTER runs first, outer SORT ranks its result", 13, GREY)

X1, X3 = 60, 1140-TW
GAP = (X3 - X1 - 2*TW) / 2
X2 = X1 + TW + GAP
table(X1, data, "src", "tblSales", "30 transactions, in date order")
mem = [r for r in data if r[3] >= T]
table(X2, mem, "mem", "In memory", "never written to the sheet")
table(X3, sorted(mem, key=lambda r: -r[3]), "out", "Spilled top-list", "highest revenue first")

def fbox(cx, y, name, sub, color):
    s.rect(cx-46, y, 92, 34, color, None, 5); s.t(cx, y+22, name, 14, "#FFFFFF", "middle", "700")
    s.t(cx, y+52, sub, 12, GREY, "middle", font=MONO)
    s.add(f'<line x1="{cx-GAP/2+6}" y1="{y+17}" x2="{cx-48}" y2="{y+17}" stroke="{GREY}" stroke-width="1.6"/>')
    s.add(f'<line x1="{cx+48}" y1="{y+17}" x2="{cx+GAP/2-8}" y2="{y+17}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
c1 = X1+TW+GAP/2; c2 = X2+TW+GAP/2
fbox(c1, 380, "FILTER", ">= $C$2", "#C2611F")
fbox(c2, 380, "SORT", "7, -1", NAVY)
# threshold input feeding FILTER
s.rect(c1-46, 296, 92, 48, CARD, ORANGE, 4, 1.5)
s.t(c1, 314, "C2 threshold", 11, GREY, "middle", "700")
s.t(c1, 335, "2,500", 16, weight="700", anchor="middle")
s.add(f'<line x1="{c1}" y1="345" x2="{c1}" y2="376" stroke="{ORANGE}" stroke-width="1.6" marker-end="url(#ah)"/>')

s.t(60, 600, "One cell, no helper columns: change the threshold and the top-list re-spills.", 18, weight="700")
s.save(sys.argv[1])
