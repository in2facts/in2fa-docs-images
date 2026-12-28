import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; HL = "#FDE9DC"; WEST = "#4A86C5"
s = Svg(1200, 680, "GROUPBY sums revenue and bonus per region and sorts the regions by revenue, descending")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "GROUPBY: one row per group, in one formula", 0,
         "GROUPBY groups the rows by a field and aggregates the values: a PivotTable as a formula.")
s.chip(60, 160, "= GROUPBY( CHOOSECOLS( B29#, 1 ), CHOOSECOLS( B29#, {3, 4} ), SUM, 0, 0, -2 )")
col = {"North": NAVY, "East": ORANGE, "South": GREY, "West": WEST}
src = [("North", "Laptop", "5,700", "285.00"), ("East", "Laptop", "4,750", "237.50"), ("West", "Laptop", "3,800", "190.00"),
       ("North", "Laptop", "2,850", "142.50"), ("South", "Laptop", "2,850", "142.50"), None, ("East", "Monitor", "880", "44.00")]
res = [("North", "14,910", "745.50"), ("East", "9,660", "483.00"), ("South", "8,515", "425.75"), ("West", "6,070", "303.50")]
Y, RH = 268, 30
def pill(x, y, w, txt, fill=BLUE, fg=NAVY):
    s.rect(x, y, w, 22, fill, rx=11); s.t(x+w/2, y+15, txt, 12, fg, "middle", "700", MONO)
# source
SX = 60; SW = [72, 78, 74, 72]; heads = ["Region", "Product", "Revenue", "Bonus"]; anc = ["start", "start", "end", "end"]
s.t(SX, Y-46, "B29#", 12, NAVY, weight="700", font=MONO)
pill(SX, Y-30, 72, "row_fields")
pill(SX+150, Y-30, 146, "values")
cx = SX
for h, w, a in zip(heads, SW, anc):
    s.rect(cx, Y, w, RH, NAVY); s.t(cx+8 if a == "start" else cx+w-8, Y+20, h, 12, "#FFFFFF", a, "700"); cx += w
TW = sum(SW); y = Y+RH; ymid = []
for r in src:
    h = 20 if r is None else RH
    s.rect(SX, y, TW, h, CARD, LIGHT)
    if r is None:
        c2 = SX
        for w in SW: s.t(c2+w/2, y+14, "⋮", 12, FADE, "middle"); c2 += w
        ymid.append(None)
    else:
        s.rect(SX, y, 5, h, col[r[0]]); c2 = SX
        for v, w, a in zip(r, SW, anc): s.t(c2+10 if a == "start" else c2+w-8, y+20, v, 12, anchor=a); c2 += w
        ymid.append((y+h/2, r[0]))
    y += h
sbot = y
s.rect(SX, Y, TW, sbot-Y, "none", LIGHT)
s.rect(SX, Y, 72, sbot-Y, "none", SPILL, 0, 1.4); s.rect(SX+150, Y, 146, sbot-Y, "none", SPILL, 0, 1.4)
# result
RX = 680; RW = [100, 130, 120]; rh = ["Region", "Total revenue", "Total bonus"]
for k, (h, w) in enumerate(zip(rh, RW)):
    x = RX+sum(RW[:k])
    s.add(f'<circle cx="{x+w/2}" cy="{Y-18}" r="10" fill="{ORANGE if k == 1 else LIGHT}"/>')
    s.t(x+w/2, Y-14, str(k+1), 11, "#FFFFFF" if k == 1 else GREY, "middle", "700")
    s.rect(x, Y, w, RH, NAVY); s.t(x+8 if k == 0 else x+w-8, Y+20, h + (" ▼" if k == 1 else ""), 12, "#FFFFFF", "start" if k == 0 else "end", "700")
yr = {}
for k, (reg, rv, bo) in enumerate(res):
    y = Y+RH+k*RH; yr[reg] = y+RH/2; x = RX
    for i, (v, w) in enumerate(zip((reg, rv, bo), RW)):
        s.rect(x, y, w, RH, HL if i == 1 else CARD, LIGHT)
        s.t(x+12 if i == 0 else x+w-8, y+20, v, 13, NAVY, "start" if i == 0 else "end", "700" if i < 2 else "400"); x += w
    s.rect(RX, y, 5, RH, col[reg])
s.rect(RX, Y, sum(RW), RH*5, "none", SPILL, 0, 1.6)
s.t(RX-14, Y-14, "field number (for sort_order)", 12, GREY, "end", "700")
s.t(RX+sum(RW), Y-40, "sort_order = −2: field 2, descending", 12, ORANGE, "end", "700")
# flows
for m in ymid:
    if not m: continue
    y0, reg = m; y1 = yr[reg]
    s.add(f'<path d="M{SX+TW+6} {y0} C {SX+TW+130} {y0}, {RX-130} {y1}, {RX-8} {y1}" fill="none" stroke="{col[reg]}" stroke-width="1.6" opacity="0.85"/>')
s.rect(462, Y+60, 116, 50, CARD, ORANGE, 6, 1.4)
s.t(520, Y+82, "SUM", 14, NAVY, "middle", "700", MONO); s.t(520, Y+100, "per region", 12, GREY, "middle")
# argument notes
ny = Y+RH*5+30
for k, (a, t) in enumerate([("function = SUM", "applies to both value columns"), ("total_depth = 0", "no grand-total row"), ("field_headers = 0", "the header row is typed by hand")]):
    s.t(RX, ny+k*22, a, 12, NAVY, weight="700", font=MONO); s.t(RX+150, ny+k*22, t, 12, GREY)
# band
s.rect(60, 552, 1080, 44, HL)
s.t(84, 579, "This formula is the report: change a transaction and the totals recalculate. No Refresh button, unlike a PivotTable.", 14, NAVY)
s.returns("TABLE")
s.t(60, 656, "Group by Region, sum Revenue and Bonus, sort by revenue: one formula.", 18, weight="700")
s.save(sys.argv[1])
