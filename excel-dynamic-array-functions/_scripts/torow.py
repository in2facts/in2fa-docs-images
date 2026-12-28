import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; R1 = "#FCDCC6"; R2 = "#D6E4F2"
s = Svg(1200, 680, "TOROW and TOCOL flatten a 2 by 3 array into one row or one column, read row by row or column by column")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "TOROW &amp; TOCOL: flatten an array", 0,
         "TOROW turns an array into one row, TOCOL into one column; you choose the reading order.")
vals = [["1", "2", "3"], ["4", "5", "6"]]
fill = {v: (R1 if r == 0 else R2) for r, row in enumerate(vals) for v in row}
def cell(x, y, w, h, v, fs=14):
    s.rect(x, y, w, h, fill.get(v, CARD), LIGHT); s.t(x+w/2, y+h/2+5, v, fs, NAVY, "middle", "700")
def label(x, y, txt): s.t(x, y, txt, 13, NAVY, weight="700", font=MONO)
rowwise = ["1", "2", "3", "4", "5", "6"]; colwise = ["1", "4", "2", "5", "3", "6"]
T = 196
# source array
label(60, T+14, "array")
for r, row in enumerate(vals):
    for c, v in enumerate(row): cell(60+c*56, T+26+r*44, 56, 44, v, 16)
s.rect(60, T+26, 168, 88, "none", NAVY, 0, 1.4)
s.rect(60, T+132, 14, 10, R1, LIGHT); s.t(80, T+141, "row 1", 12, GREY)
s.rect(130, T+132, 14, 10, R2, LIGHT); s.t(150, T+141, "row 2", 12, GREY)
s.add(f'<path d="M244 {T+70} H330" fill="none" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
# TOROW
BX = 350
label(BX, T+14, "= TOROW( array )")
for k, v in enumerate(rowwise): cell(BX+k*44, T+26, 44, 36, v)
s.t(BX, T+82, "row by row (default)", 12, GREY)
label(BX, T+124, "= TOROW( array, , TRUE )")
for k, v in enumerate(colwise): cell(BX+k*44, T+136, 44, 36, v)
s.t(BX, T+192, "column by column: scan_by_column = TRUE", 12, GREY)
# TOCOL
for j, (lab, seq, note) in enumerate([("= TOCOL( array )", rowwise, "row by row"), ("= TOCOL( array, , TRUE )", colwise, "column by column")]):
    x = 720 + j*220
    label(x, T+14, lab)
    for k, v in enumerate(seq): cell(x, T+26+k*30, 56, 30, v)
    s.t(x, T+222, note, 12, GREY)
# ignore strip
IY = 440
s.rect(60, IY, 1080, 164, CARD, LIGHT)
s.t(84, IY+32, "ignore: skip blanks and errors", 16, weight="700")
for k, (n, t) in enumerate([("0", "keep everything (default)"), ("1", "skip blanks"), ("2", "skip errors"), ("3", "skip blanks and errors")]):
    s.num(94, IY+58+k*25, n, 9); s.t(110, IY+63+k*25, t, 13, GREY)
src = [["Laptop", "Mouse", "#N/A"], ["Monitor", "", "#N/A"]]
GX, GY, CW, CH = 400, IY+40, 76, 30
label(GX, IY+30, "array")
for r, row in enumerate(src):
    for c, v in enumerate(row):
        na = v == "#N/A"
        s.rect(GX+c*CW, GY+r*CH, CW, CH, HL if na else CARD, LIGHT)
        s.t(GX+c*CW+CW/2, GY+r*CH+20, v, 12, ORANGE if na else NAVY, "middle", "700" if na else "400")
s.t(GX, GY+2*CH+22, "the blank cell and both #N/A are skipped", 12, GREY)
s.add(f'<path d="M{GX+3*CW+16} {GY+CH} H{GX+3*CW+160}" fill="none" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(GX+3*CW+88, GY+CH-10, "TOCOL( array, 3 )", 12, NAVY, "middle", "700", MONO)
OX = GX+3*CW+180
for k, v in enumerate(["Laptop", "Mouse", "Monitor"]):
    s.rect(OX, GY+k*CH, 90, CH, CARD, LIGHT); s.t(OX+10, GY+k*CH+20, v, 12)
s.rect(OX, GY, 90, 3*CH, "none", SPILL, 0, 1.6)
s.t(OX+110, GY+36, "Only real values are left,", 13, GREY)
s.t(OX+110, GY+56, "ready for UNIQUE and SORT.", 13, GREY)
s.t(60, 650, "Flatten first, then clean: ignore = 3 removes the #N/A that HSTACK pads with.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
