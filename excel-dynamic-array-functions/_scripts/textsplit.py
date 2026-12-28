import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; HL = "#FDE9DC"; CB = "#C9DCE7"
s = Svg(1200, 680, "TEXTJOIN merges the staff column into one text; TEXTSPLIT splits it into Name, Department and Location")
s.header("Text processing &amp; iteration", "Excel dynamic array functions", "TEXTSPLIT: one text into rows and columns", 0,
         "Join the column into one text, then split it on two delimiters: one for columns, one for rows.")
s.chip(60, 160, '= TEXTSPLIT( TEXTJOIN( CHAR( 10 ), TRUE, tblStaff[Raw text] ), " - ", CHAR( 10 ) )')
def arrow(x1, x2, y): s.add(f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
people = [("Jan Peeters", "Marketing", "Antwerp"), ("Sofie Willems", "Sales", "Ghent"), ("Bram Van Damme", "IT", "Brussels"),
          None, ("Kristof Lemmens", "IT", "Ghent")]
Y, RH = 270, 30
def stage(x, n, title, sub):
    s.num(x+11, Y-46, n, 11); s.t(x+28, Y-41, title, 13, NAVY, weight="700", font=MONO); s.t(x, Y-14, sub, 12, GREY)
# 1 source column
X1, W1 = 60, 250
stage(X1, "1", "tblStaff[Raw text]", "18 rows of raw text")
s.rect(X1, Y, W1, RH, NAVY); s.t(X1+10, Y+20, "Raw text", 12, "#FFFFFF", weight="700")
for k, p in enumerate(people):
    y = Y+RH+k*RH
    s.rect(X1, y, W1, RH, CARD, LIGHT)
    s.t(X1+10 if p else X1+W1/2, y+20, " - ".join(p) if p else "⋮", 12, NAVY if p else FADE, "start" if p else "middle")
bot = Y+RH+len(people)*RH
arrow(X1+W1+8, 372, Y+3*RH)
# 2 one text value
X2, W2, CW = 384, 300, 6.6
stage(X2, "2", "TEXTJOIN( CHAR( 10 ), TRUE, … )", "one single text value")
s.rect(X2, Y, W2, bot-Y, CARD, NAVY, 0, 1.4)
for k, p in enumerate(people):
    y = Y+RH+k*RH+2; x = X2+14
    if p is None: s.t(X2+W2/2, y+16, "⋮", 12, FADE, "middle"); continue
    for i, part in enumerate(p):
        s.t(x, y+16, part, 12, NAVY, font=MONO); x += len(part)*CW
        if i < 2:
            s.rect(x+1, y+3, 3*CW-2, 18, CB, rx=3); s.t(x, y+16, " - ", 12, NAVY, weight="700", font=MONO); x += 3*CW
    if k < len(people)-1:
        s.rect(x+3, y+3, 16, 18, ORANGE, rx=3); s.t(x+11, y+16, "↵", 12, "#FFFFFF", "middle", "700")
arrow(X2+W2+8, 746, Y+3*RH)
# 3 result
X3 = 760; WS = [132, 100, 92]
stage(X3, "3", 'TEXTSPLIT( …, " - ", CHAR( 10 ) )', "3 columns × 18 rows, spilled")
cx = X3
for h, w in zip(["Name", "Department", "Location"], WS):
    s.rect(cx, Y, w, RH, NAVY); s.t(cx+10, Y+20, h, 12, "#FFFFFF", weight="700"); cx += w
for k, p in enumerate(people):
    y = Y+RH+k*RH; cx = X3
    for i, w in enumerate(WS):
        s.rect(cx, y, w, RH, CARD, LIGHT)
        s.t(cx+10 if p else cx+w/2, y+20, p[i] if p else "⋮", 12, NAVY if p else FADE, "start" if p else "middle"); cx += w
s.rect(X3, Y, sum(WS), bot-Y, "none", SPILL, 0, 1.6)
# legend
ly = bot+30
s.rect(X2, ly-14, 3*CW+6, 18, CB, rx=3); s.t(X2+3, ly, " - ", 12, NAVY, weight="700", font=MONO)
s.t(X2+30, ly, "col_delimiter: starts a new column", 13, GREY)
s.rect(X2+290, ly-14, 16, 18, ORANGE, rx=3); s.t(X2+298, ly-1, "↵", 12, "#FFFFFF", "middle", "700")
s.t(X2+314, ly, "row_delimiter CHAR( 10 ): starts a new row", 13, GREY)
# options strip
SY = 500
s.rect(60, SY, 1080, 118, CARD, LIGHT)
def cells(x, y, vals, w=64):
    for i, v in enumerate(vals):
        na = v == "#N/A"
        s.rect(x+i*w, y, w, 24, HL if na else CARD, LIGHT)
        s.t(x+i*w+w/2, y+16, v, 12, ORANGE if na else NAVY, "middle", "700" if na else "400")
s.t(84, SY+30, "ignore_empty", 15, weight="700", font=MONO)
s.t(84, SY+52, 'TEXTSPLIT( "Jan,,Ghent", "," )', 12, NAVY, font=MONO)
s.t(84, SY+80, "FALSE (default)", 12, GREY); cells(200, SY+64, ["Jan", "", "Ghent"])
s.t(84, SY+106, "TRUE", 12, GREY); cells(200, SY+90, ["Jan", "Ghent"])
s.add(f'<line x1="600" y1="{SY+18}" x2="600" y2="{SY+100}" stroke="{LIGHT}"/>')
s.t(624, SY+30, "pad_with", 15, weight="700", font=MONO)
s.t(624, SY+52, "rows with fewer parts are padded", 12, GREY)
cells(624, SY+64, ["Jan", "IT", "Ghent"]); cells(624, SY+88, ["Sofie", "Sales", "#N/A"])
s.t(840, SY+80, "default: #N/A", 12, GREY)
s.t(840, SY+104, 'pad_with "": an empty cell instead', 12, GREY)
s.t(60, 656, "Join the column first, then split it once: one formula that grows with the table.", 18, weight="700")
s.returns("TABLE")
s.save(sys.argv[1])
