import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; RED = "#C0392B"
CW, CH = 54, 26
s = Svg(1200, 650, "Broadcasting: a single cell, row or column is stretched to fit; other size mismatches return #N/A")
s.header("Dynamic arrays", "Excel dynamic array functions", "Broadcasting", 0,
         "When two arrays are combined, a single cell, row or column is stretched to fit the other one.")

def grid(x, y, rows, ghost=(), hl=(), fill=CARD):
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            cx, cy = x+c*CW, y+r*CH
            g = (r, c) in ghost
            if g:
                s.add(f'<rect x="{cx}" y="{cy}" width="{CW}" height="{CH}" fill="{BG}" stroke="{GREY}" stroke-dasharray="3 3"/>')
            else:
                s.rect(cx, cy, CW, CH, "#FDE9DC" if (r, c) in hl else fill, LIGHT)
            s.t(cx+CW-8, cy+18, v, 13, "#A9AAAA" if g else (ORANGE if (r, c) in hl else NAVY), "end",
                "700" if (r, c) in hl else "400")
    return x+len(rows[0])*CW, y+len(rows)*CH
def op(x, y, sym): s.t(x, y, sym, 20, GREY, "middle", "700")

panels = [("Single cell", "stretched down every row", "= tblSales[Revenue] * $C$2", "Works: one rate for every row"),
          ("Column and row", "both stretched into a grid", "= B3:B5 * C2:E2", "Works: every row times every column"),
          ("Different sizes", "nothing to stretch", "= B2:B5 + C2:C4", "Missing values become #N/A")]
for i, (t, sub, f, cap) in enumerate(panels):
    x = 60 + i*367
    s.rect(x, 170, 346, 410, CARD, LIGHT)
    s.num(x+30, 204, i+1)
    s.t(x+52, 211, t, 20, weight="700")
    s.t(x+24, 236, sub, 14, GREY)
    s.chip(x+24, 250, f)
    ok = i < 2
    s.t(x+24, 558, "✓" if ok else "✗", 16, "#217346" if ok else RED, weight="700")
    s.t(x+46, 558, cap, 14, weight="700")

Y = 300
# 1: column * single cell (ghosted copies)
x = 84
e, _ = grid(x, Y, [["450"], ["300"], ["520"]]); op(e+22, Y+45, "×")
grid(e+44, Y, [["1.1"], ["1.1"], ["1.1"]], ghost={(1, 0), (2, 0)})
op(x+80, Y+102, "=")
grid(x+53, Y+112, [["495"], ["330"], ["572"]])
s.rect(x+53, Y+112, CW, 3*CH, "none", SPILL, 0, 1.5)

# 2: column * row -> grid
x = 451
grid(x, Y, [["100"], ["200"], ["300"]], fill=CARD); op(x+CW+20, Y+45, "×")
grid(x+CW+40, Y, [["1.00", "1.05", "1.10"], ["1.00", "1.05", "1.10"], ["1.00", "1.05", "1.10"]],
     ghost={(1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)})
op(x+150, Y+102, "=")
gx = x+70
grid(gx, Y+112, [["100", "105", "110"], ["200", "210", "220"], ["300", "315", "330"]])
s.rect(gx, Y+112, 3*CW, 3*CH, "none", SPILL, 0, 1.5)
s.add(f'<path d="M{x+CW+2} {Y+13} H{x+CW+30}" stroke="none"/>')

# 3: 4 rows + 3 rows -> #N/A
x = 818
e, _ = grid(x+30, Y, [["450"], ["300"], ["520"], ["180"]]); op(e+22, Y+58, "+")
grid(e+44, Y, [["10"], ["20"], ["30"]])
s.add(f'<rect x="{e+44}" y="{Y+3*CH}" width="{CW}" height="{CH}" fill="none" stroke="{RED}" stroke-dasharray="3 3"/>')
s.t(e+44+CW/2, Y+3*CH+18, "?", 14, RED, "middle", "700")
op(x+110, Y+122, "=")
grid(x+83, Y+130, [["460"], ["320"], ["550"], ["#N/A"]], hl={(3, 0)})
s.rect(x+83, Y+130, CW, 4*CH, "none", SPILL, 0, 1.5)

s.t(60, 624, "Check the shapes first: only a single cell, row or column can be stretched.", 18, weight="700")
s.save(sys.argv[1])
