import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; HL = "#FDE9DC"
s = Svg(1200, 680, "HSTACK pastes three single columns side by side into one 3-column array")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "HSTACK: paste columns side by side", 0,
         "HSTACK places each array to the right of the previous one, in the order you list them.")
s.chip(60, 174, "= HSTACK( tblSales[Region], tblSales[Product], tblSales[Revenue] )")
RH, DOT, W = 24, 18, 120
cols = [("tblSales[Region]", "Region", NAVY, "start", ["North", "North", "South", "East", None, "East"]),
        ("tblSales[Product]", "Product", ORANGE, "start", ["Laptop", "Monitor", "Monitor", "Laptop", None, "Laptop"]),
        ("tblSales[Revenue]", "Revenue", GREY, "end", ["2,850", "1,320", "880", "3,800", None, "2,850"])]
def column(x, y, head, color, anchor, vals):
    s.rect(x, y, W, 5, color)
    s.rect(x, y+5, W, RH, NAVY)
    s.t(x+10 if anchor == "start" else x+W-10, y+22, head, 12, "#FFFFFF", anchor, "700")
    yy = y+5+RH
    for v in vals:
        h = DOT if v is None else RH
        s.rect(x, yy, W, h, CARD)
        if v is None: s.t(x+W/2, yy+13, "⋮", 12, FADE, "middle")
        else: s.t(x+10 if anchor == "start" else x+W-10, yy+17, v, 12, anchor=anchor)
        s.add(f'<line x1="{x}" y1="{yy+h}" x2="{x+W}" y2="{yy+h}" stroke="{LIGHT}"/>')
        yy += h
    return yy
# sources
Y = 256
for i, (ref, head, color, a, vals) in enumerate(cols):
    x = 60 + i*(W+24)
    s.t(x, Y-10, ref, 12, NAVY, weight="700", font=MONO)
    b = column(x, Y, head, color, a, vals)
    s.rect(x, Y, W, b-Y, "none", LIGHT)
# arrow
s.add(f'<path d="M488 {(Y+b)/2} H586" fill="none" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(537, (Y+b)/2-10, "HSTACK", 12, GREY, "middle", "700")
# result
RX = 610
s.t(RX, Y-10, "spilled result: 1 + 1 + 1 = 3 columns, 21 rows", 13, GREY, weight="700")
for i, (ref, head, color, a, vals) in enumerate(cols):
    column(RX + i*W, Y, head, color, a, vals)
s.rect(RX, Y, 3*W, b-Y, "none", SPILL, 0, 1.6)
for i, (ref, head, color, a, vals) in enumerate(cols):
    s.t(RX + i*W + W/2, b+20, f"argument {i+1}", 12, color if color != NAVY else NAVY, "middle", "700")
# inset strip: different heights
IX, IY, CW, CH = 60, 458, 42, 24
s.rect(IX, IY, 1080, 150, CARD, LIGHT)
s.t(IX+24, IY+34, "Different heights?", 16, weight="700")
s.t(IX+24, IY+56, "missing cells become #N/A", 13, GREY)
def blk(x, y, vals, colors):
    for r, row in enumerate(vals):
        for c, v in enumerate(row):
            na = v == "#N/A"
            s.rect(x+c*CW, y+r*CH, CW, CH, HL if na else CARD, LIGHT)
            s.t(x+c*CW+CW/2, y+r*CH+16, v, 11, ORANGE if na else NAVY, "middle", "700" if na else "400")
    for c, col in enumerate(colors): s.rect(x+c*CW, y-4, CW, 4, col)
by = IY+40
blk(400, by, [["A"], ["A"], ["A"]], [NAVY]); s.t(400+CW/2, by+3*CH+20, "3 rows", 12, GREY, "middle")
blk(500, by, [["B"], ["B"]], [ORANGE]); s.t(500+CW/2, by+3*CH+20, "2 rows", 12, GREY, "middle")
s.add(f'<path d="M586 {by+36} H676" fill="none" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(630, by+26, "HSTACK", 12, GREY, "middle", "700")
blk(700, by, [["A", "B"], ["A", "B"], ["A", "#N/A"]], [NAVY, ORANGE])
s.rect(700, by, 2*CW, 3*CH, "none", SPILL, 0, 1.4)
s.t(820, by+28, "The result is as tall as the tallest argument;", 13, GREY)
s.t(820, by+48, "shorter arguments are padded with #N/A.", 13, GREY)
s.t(60, 650, "Rows pair by position: give every argument the same number of rows, in the same order.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
