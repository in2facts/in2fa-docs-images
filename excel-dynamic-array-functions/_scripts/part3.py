import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
C1, C2, C3 = BLUE, HL, "#E3F1E8"
s = Svg(1200, 680, "Part 3, Text processing and iteration: TEXTSPLIT splits text into rows and columns; MAP, SCAN and MAKEARRAY run your own LAMBDA calculation for every element; applied in the personnel case study")
s.header("Text processing &amp; iteration", "Excel dynamic array functions", "Part 3: Text processing &amp; iteration", 0,
         "Split text into clean columns, and run your own calculation over every element of an array.")
def pill(x, y):
    s.rect(x-22, y-14, 22, 19, BLUE, None, 9.5); s.t(x-11, y, "T", 12, NAVY, "middle", "700")
def card(x, y, w, h, n, title, sub):
    s.rect(x, y, w, h, CARD, LIGHT)
    s.num(x+26, y+30, n, 12)
    s.t(x+48, y+36, title, 18, weight="700")
    s.t(x+24, y+62, sub, 13, GREY)
def cell(x, y, w, h, txt="", fill=CARD, color=NAVY, size=13, mono=True, anchor="middle", weight="400"):
    s.rect(x, y, w, h, fill, "#B9BABA", 0, 0.8)
    if txt != "":
        tx = x+w/2 if anchor == "middle" else x+6
        s.t(tx, y+h/2+5, txt, size, color, anchor, weight, font=MONO if mono else None)
def arrow(x1, y1, x2, y2):
    s.add(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
def fn_head(x, y, w, name, desc):
    s.t(x, y, name, 16, NAVY, weight="700", font=MONO)
    pill(x+w, y-1)
    s.t(x, y+20, desc, 12, GREY)
Y, H = 172, 300
# ---------- 1 split text ----------
X1, W1 = 60, 380
card(X1, Y, W1, H, 1, "Split text", "one text into rows and columns")
fn_head(X1+24, Y+100, W1-48, "TEXTSPLIT", "splits on delimiters, into columns and rows")
rx, ry = X1+24, Y+144
s.rect(rx, ry, W1-48, 30, "#F6F6F6", None, 4)
x = rx+12
for part, delim in [("Jan Peeters", True), ("Marketing", True), ("Antwerp", False)]:
    s.t(x, ry+20, part, 13, NAVY, font=MONO); x += len(part)*7.15
    if delim:
        s.rect(x+2, ry+6, 3*7.15+2, 18, HL, ORANGE, 3, 1)
        s.t(x+3, ry+20, " - ", 13, ORANGE, weight="700", font=MONO); x += 3*7.15+6
arrow(X1+W1/2, ry+36, X1+W1/2, ry+58)
cx, cy = X1+24, ry+66
for txt, w, f in [("Jan Peeters", 128, C1), ("Marketing", 104, C2), ("Antwerp", 100, C3)]:
    cell(cx, cy, w, 28, txt, f); cx += w
s.t(X1+24, Y+H-28, "each \" - \" starts a new column,", 12, GREY)
s.t(X1+24, Y+H-12, "each line feed a new row", 12, GREY)
# ---------- 2 iterate ----------
X2, W2 = 470, 670
card(X2, Y, W2, H, 2, "Iterate with LAMBDA", "your own calculation for every element, without helper columns")
A = [5, 3, 4]
cols = [("MAP", "one result per element", [10, 6, 8], ["MAP( A,", "  LAMBDA( x, x * 2 ) )"]),
        ("SCAN", "a running result", [5, 8, 12], ["SCAN( 0, A,", "  LAMBDA( a, x, a + x ) )"]),
        ("MAKEARRAY", "a new array, cell by cell", None, ["MAKEARRAY( 3, 3,", "  LAMBDA( r, c, r * c ) )"])]
for i, (nm, desc, out, f) in enumerate(cols):
    x0 = X2+24 + i*214
    if i: s.add(f'<path d="M{x0-14} {Y+84} V{Y+H-16}" stroke="{LIGHT}" stroke-width="1" stroke-dasharray="4 4"/>')
    fn_head(x0, Y+100, 190, nm, desc)
    gy = Y+142
    if out:
        s.t(x0+22, gy-6, "A", 11, GREY, "middle", "700", font=MONO)
        for r, v in enumerate(A): cell(x0, gy+r*26, 44, 26, str(v))
        arrow(x0+52, gy+39, x0+92, gy+39)
        for r, v in enumerate(out): cell(x0+100, gy+r*26, 52, 26, str(v), C3 if nm == "MAP" else C2, weight="700")
        s.rect(x0+100, gy, 52, 78, "none", SPILL, 0, 1.6)
        if nm == "SCAN":
            for r, t in enumerate(["5", "5 + 3", "8 + 4"]):
                s.t(x0+158, gy+r*26+18, t, 11, GREY, font=MONO)
        else:
            s.t(x0+158, gy+18, "5 × 2", 11, GREY)
    else:
        for r in range(3):
            for c in range(3):
                cell(x0+20+c*40, gy+r*26, 40, 26, str((r+1)*(c+1)), C1)
        s.rect(x0+20, gy, 120, 78, "none", SPILL, 0, 1.6)
        for c in range(3): s.t(x0+40+c*40, gy-6, f"c={c+1}", 10, GREY, "middle", font=MONO)
        for r in range(3): s.t(x0+14, gy+r*26+18, f"r={r+1}", 10, GREY, "end", font=MONO)
    s.t(x0, Y+H-30, f[0], 12, NAVY, font=MONO)
    s.t(x0, Y+H-13, f[1], 12, NAVY, font=MONO)
arrow(X1+W1+4, Y+H/2, X2-6, Y+H/2)
# ---------- case study ----------
SY = 492
s.rect(60, SY, 1080, 104, CARD, LIGHT)
s.t(84, SY+30, "Case study: the staff list", 16, weight="700")
s.t(84, SY+52, "one raw text column becomes Name, Department", 13, GREY)
s.t(84, SY+70, "and Location, growing with every new employee", 13, GREY)
s.t(84, SY+90, "2 exercises: Assignment, Staff list, Solution", 12, NAVY, weight="700")
rx = 440
cell(rx, SY+16, 230, 18, "Raw text (tblStaff)", NAVY, "#FFFFFF", 11, False, "start", "700")
for r, t in enumerate(["Jan Peeters - Marketing - Antwerp", "Sofie Willems - Sales - Ghent", "Bram Van Damme - IT - Brussels"]):
    cell(rx, SY+34+r*18, 230, 18, t, CARD, NAVY, 10.5, True, "start")
arrow(rx+240, SY+50, rx+300, SY+50)
s.t(rx+270, SY+42, "TEXTJOIN", 10, GREY, "middle", font=MONO)
s.t(rx+270, SY+66, "TEXTSPLIT", 10, GREY, "middle", font=MONO)
tx = rx+310
heads = [("Name", 124, C1), ("Department", 96, C2), ("Location", 84, C3)]
data = [("Jan Peeters", "Marketing", "Antwerp"), ("Sofie Willems", "Sales", "Ghent"), ("Bram Van Damme", "IT", "Brussels")]
x = tx
for j, (h, w, f) in enumerate(heads):
    cell(x, SY+16, w, 18, h, NAVY, "#FFFFFF", 11, False, "start", "700")
    for r in range(3): cell(x, SY+34+r*18, w, 18, data[r][j], f, NAVY, 11, False, "start")
    x += w
s.rect(tx, SY+34, x-tx, 54, "none", SPILL, 0, 1.6)
s.t(60, 650, "Split the text once, then let LAMBDA repeat the calculation for every element.", 18, weight="700")
s.save(sys.argv[1])
