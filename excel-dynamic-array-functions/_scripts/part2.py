import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
C1, C2, C3, C4 = BLUE, HL, "#E3F1E8", "#EDEDED"
s = Svg(1200, 680, "Part 2, Reshaping and combining: combine with VSTACK and HSTACK, clean and select with TRIMRANGE, CHOOSECOLS and CHOOSEROWS, reshape with TOROW and TOCOL, applied in the consolidation case study")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "Part 2: Reshaping &amp; combining", 0,
         "Knead arrays: combine them, clean and select from them, and reshape them into one line.")
def pill(x, y):
    s.rect(x-22, y-14, 22, 19, BLUE, None, 9.5); s.t(x-11, y, "T", 12, NAVY, "middle", "700")
def card(x, y, w, h, n, title, sub):
    s.rect(x, y, w, h, CARD, LIGHT)
    s.num(x+26, y+30, n, 12)
    s.t(x+48, y+36, title, 18, weight="700")
    s.t(x+24, y+62, sub, 13, GREY)
def grid(x, y, rows, cols, fill=CARD, cw=12, ch=9, fills=None):
    for r in range(rows):
        for c in range(cols):
            f = fills(r, c) if fills else fill
            s.rect(x+c*cw, y+r*ch, cw, ch, f, "#B9BABA" if f != "none" else None, 0, 0.8)
def flow(x1, x2, y):
    s.add(f'<path d="M{x1} {y} H{x2}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
def fn_row(x, y, w, name, l1, l2, glyph):
    glyph(x+24, y-22)
    s.t(x+100, y-6, name, 15, NAVY, weight="700", font=MONO)
    s.t(x+100, y+12, l1, 12, GREY)
    if l2: s.t(x+100, y+27, l2, 12, GREY)
    pill(x+w-20, y-6)
Y, H = 172, 300
# glyphs
def g_vstack(x, y):
    grid(x, y, 2, 3, C1); grid(x, y+20, 2, 3, C2)
def g_hstack(x, y):
    grid(x, y+4, 3, 2, C1); grid(x+28, y+4, 3, 2, C2)
def g_trim(x, y):
    grid(x, y, 3, 4, C3)
    s.add(f'<rect x="{x}" y="{y+27}" width="48" height="16" fill="none" stroke="{FADE}" stroke-dasharray="3 2"/>')
    s.rect(x-2, y-2, 52, 31, "none", SPILL, 0, 1.6)
def g_cols(x, y):
    grid(x, y+4, 4, 4, fills=lambda r, c: C1 if c in (0, 2) else CARD)
def g_rows(x, y):
    grid(x, y, 5, 4, cw=12, ch=8, fills=lambda r, c: C2 if r in (0, 1) else CARD)
def g_torow(x, y):
    grid(x, y, 2, 2, C3); s.add(f'<path d="M{x+27} {y+9} h6" stroke="{GREY}" stroke-width="1.2" marker-end="url(#ah)"/>')
    grid(x+36, y+5, 1, 4, C3, cw=7)
def g_tocol(x, y):
    grid(x, y, 2, 2, C3); s.add(f'<path d="M{x+27} {y+9} h6" stroke="{GREY}" stroke-width="1.2" marker-end="url(#ah)"/>')
    grid(x+38, y-6, 4, 1, C3, cw=10, ch=9)
# ---------- 1 combine ----------
X1, W1 = 60, 340
card(X1, Y, W1, H, 1, "Combine", "several arrays become one")
fn_row(X1, Y+118, W1, "VSTACK", "stacks arrays row by row:", "the rows add up", g_vstack)
fn_row(X1, Y+204, W1, "HSTACK", "places arrays side by side:", "the columns add up", g_hstack)
# ---------- 2 clean & select ----------
X2, W2 = 430, 400
card(X2, Y, W2, H, 2, "Clean &amp; select", "keep only what you need")
fn_row(X2, Y+112, W2, "TRIMRANGE", "drops blank rows and columns", "around the data", g_trim)
fn_row(X2, Y+180, W2, "CHOOSECOLS", "picks columns, in your order", None, g_cols)
fn_row(X2, Y+248, W2, "CHOOSEROWS", "picks rows, e.g. the first or last n", None, g_rows)
# ---------- 3 reshape ----------
X3, W3 = 860, 280
card(X3, Y, W3, H, 3, "Reshape", "a table into one line")
fn_row(X3, Y+118, W3, "TOROW", "a table into one row", None, g_torow)
fn_row(X3, Y+184, W3, "TOCOL", "a table into one column", None, g_tocol)
s.t(X3+24, Y+232, "both can skip blanks and errors", 12, GREY, style="italic")
pill(X3+W3-24, Y+H-24); s.t(X3+W3-54, Y+H-24, "returns a TABLE (spills)", 11, GREY, "end")
flow(X1+W1+4, X2-6, Y+H/2); flow(X2+W2+4, X3-6, Y+H/2)
# ---------- case study ----------
SY = 492
s.rect(60, SY, 1080, 104, CARD, LIGHT)
s.t(84, SY+30, "Case study: consolidation", 16, weight="700")
s.t(84, SY+52, "three regional tables and a messy PasteZone", 13, GREY)
s.t(84, SY+70, "become one dataset that grows on its own", 13, GREY)
sx = 470
for i, (nm, f) in enumerate([("tblNorth", C1), ("tblSouth", C2), ("tblEast", C3)]):
    x = sx + i*66
    grid(x, SY+22, 3, 4, f)
    s.t(x+24, SY+66, nm, 10, GREY, "middle", font=MONO)
px = sx + 3*66
grid(px, SY+22, 2, 4, C4)
s.add(f'<rect x="{px}" y="{SY+40}" width="48" height="14" fill="none" stroke="{FADE}" stroke-dasharray="3 2"/>')
s.t(px+24, SY+66, "PasteZone", 10, GREY, "middle", font=MONO)
s.t(px+24, SY+82, "TRIMRANGE", 10, SPILL, "middle", "700", font=MONO)
flow(px+60, px+130, SY+40)
s.t(px+95, SY+33, "VSTACK", 11, GREY, "middle", font=MONO)
ox = px+140
for j, f in enumerate([C1, C1, C2, C2, C3, C3, C4]):
    grid(ox, SY+12+j*9, 1, 4, f)
s.rect(ox, SY+12, 48, 63, "none", SPILL, 0, 2)
s.t(ox+24, SY+92, "one dataset", 10, GREY, "middle")
s.t(1116, SY+44, "5 exercises", 14, NAVY, "end", "700")
s.t(1116, SY+64, "Assignment, North / South / East,", 12, GREY, "end")
s.t(1116, SY+80, "PasteZone and Solution sheets", 12, GREY, "end")
s.t(60, 650, "Combine, clean and reshape: one formula keeps the whole dataset up to date.", 18, weight="700")
s.save(sys.argv[1])
