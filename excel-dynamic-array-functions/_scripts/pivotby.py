import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; ROWT = "#FDE9DC"; COLT = "#D6E4F2"; TOT = "#EDEDED"
s = Svg(1200, 680, "PIVOTBY builds a region by product cross-table of revenue, with a Total row and a Total column")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "PIVOTBY: a cross-table in one formula", 0,
         "PIVOTBY puts one field in the rows, another in the columns, and aggregates the values at each crossing.")
s.chip(60, 160, "= PIVOTBY( CHOOSECOLS( B29#, 1 ), CHOOSECOLS( B29#, 2 ), CHOOSECOLS( B29#, 3 ), SUM, 0, 1, , 1 )")
# field wells
WX, WY = 60, 222
s.t(WX, WY+12, "Like a PivotTable's areas", 14, weight="700")
wells = [("Rows", "Region", "row_fields", ROWT, ORANGE), ("Columns", "Product", "col_fields", COLT, SPILL), ("Values", "Sum of Revenue", "values + SUM", "#FFFFFF", NAVY)]
for k, (area, field, arg, fill, edge) in enumerate(wells):
    y = WY+30+k*66
    s.t(WX, y+12, area, 12, GREY, weight="700")
    s.rect(WX, y+18, 220, 34, fill, edge, 4, 1.4)
    s.t(WX+12, y+40, field, 13, NAVY, weight="700"); s.t(WX+208, y+40, arg, 11, NAVY, "end", font=MONO)
# grid
GX, GY = 330, 230
cols = [("", 76), ("Docking Station", 108), ("Laptop", 80), ("Monitor", 80), ("Keyboard", 80), ("Webcam", 80), ("Total", 84)]
rows = [("North", ["900", "10,450", "1,760", "900", "900", "14,910"]), ("East", ["1,080", "6,650", "880", "", "1,050", "9,660"]),
        ("West", ["", "4,750", "1,320", "", "", "6,070"]), ("South", ["", "4,750", "2,640", "1,125", "", "8,515"]),
        ("Total", ["1,980", "26,600", "6,600", "2,025", "1,950", "39,155"])]
HH, RH = 32, 30
xs = [GX]
for _, w in cols: xs.append(xs[-1]+w)
for c, (h, w) in enumerate(cols):
    f = CARD if c == 0 else (TOT if h == "Total" else COLT)
    s.rect(xs[c], GY, w, HH, f, LIGHT)
    if h: s.t(xs[c]+w-8, GY+21, h, 12, NAVY, "end", "700")
for r, (reg, vals) in enumerate(rows):
    y = GY+HH+r*RH; tot = reg == "Total"
    s.rect(xs[0], y, cols[0][1], RH, TOT if tot else ROWT, LIGHT); s.t(xs[0]+10, y+20, reg, 12, NAVY, weight="700")
    for c, v in enumerate(vals, start=1):
        istot = tot or cols[c][0] == "Total"
        s.rect(xs[c], y, cols[c][1], RH, TOT if istot else CARD, LIGHT)
        if v: s.t(xs[c]+cols[c][1]-8, y+20, v, 12, NAVY, "end", "700" if istot else "400")
        else: s.add(f'<rect x="{xs[c]+3}" y="{y+3}" width="{cols[c][1]-6}" height="{RH-6}" fill="none" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="4 3"/>')
GW = xs[-1]-GX; GH = HH+5*RH
s.rect(GX, GY, GW, GH, "none", SPILL, 0, 1.6)
# blank cell callout (West x Docking Station)
bx, by = xs[1], GY+HH+2*RH
# annotations
s.t(xs[-1]+14, GY+HH+16, "col_total_depth = 1", 12, NAVY, weight="700", font=MONO)
s.t(xs[-1]+14, GY+HH+34, "adds the Total column", 12, GREY)
ty = GY+HH+4*RH
s.t(GX, GY+GH+22, "row_total_depth = 1", 12, NAVY, weight="700", font=MONO); s.t(GX+150, GY+GH+22, "adds the Total row", 12, GREY)
s.add(f'<rect x="{GX}" y="{GY+GH+36}" width="28" height="14" fill="none" stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="4 3"/>')
s.t(GX+38, GY+GH+48, "blank cell: that combination never occurred, so PIVOTBY does not force a 0", 12, ORANGE, "start", "700")
# GROUPBY vs PIVOTBY strip
SY = 500
s.rect(60, SY, 1080, 118, CARD, LIGHT)
s.t(84, SY+30, "GROUPBY or PIVOTBY?", 15, weight="700")
def mini(x, y, ncol, nrow, hdr_col=True):
    for r in range(nrow):
        for c in range(ncol):
            f = ROWT if c == 0 and r > 0 else (COLT if r == 0 and c > 0 else ("#FFFFFF" if r and c else CARD))
            if not hdr_col and r == 0: f = NAVY
            s.rect(x+c*22, y+r*14, 22, 14, f, LIGHT)
mini(84, SY+48, 3, 5, hdr_col=False)
s.t(170, SY+62, "GROUPBY", 13, NAVY, weight="700", font=MONO)
s.t(170, SY+82, "one row per group", 13, GREY)
s.t(170, SY+100, "= a field in Rows only", 13, GREY)
mini(560, SY+48, 6, 5)
s.t(710, SY+62, "PIVOTBY", 13, ORANGE, weight="700", font=MONO)
s.t(710, SY+82, "rows × columns cross-table", 13, GREY)
s.t(710, SY+100, "= fields in Rows and Columns", 13, GREY)
s.returns("TABLE")
s.t(60, 656, "Rows, columns and values in one formula: a PivotTable that never needs a Refresh.", 18, weight="700")
s.save(sys.argv[1])
