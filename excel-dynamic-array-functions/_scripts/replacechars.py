import sys; sys.path.insert(0, sys.argv[2])
from house import *
GREEN = "#217346"; SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; PURPLE = "#7A5BA6"
s = Svg(1200, 680, "Removing illegal characters with a recursive LAMBDA: REPLACECHARS removes one character per call and calls itself with the rest, until no characters are left")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "Removing illegal characters, one call at a time", 0,
         "REPLACECHARS removes one character per call and calls itself with the rest, until none are left.")
def esc(x): return x.replace("&", "&amp;").replace("<", "&lt;")
def seg(x, y, parts, size, cw):
    for txt, col, wt in parts:
        s.t(x, y, esc(txt), size, col, weight=wt, font=MONO); x += len(txt)*cw
    return x

# ================= task 3: trace =================
PY = 156
s.rect(60, PY, 1080, 258, CARD, LIGHT)
s.num(86, PY+24, 3)
s.t(108, PY+30, "Trace the recursion: one call per illegal character", 17, weight="700")
s.t(560, PY+30, "textString = River!@# On The %Water, illegalChars = *!@#$%", 12, GREY)
cols = [("Call", 50), ("illegalChars", 130), ("LEFT( … )", 90), ("textString", 250), ("Base case?", 180)]
trace = [("*!@#$%", "*", "River!@# On The %Water"), ("!@#$%", "!", "River!@# On The %Water"),
         ("@#$%", "@", "River@# On The %Water"), ("#$%", "#", "River# On The %Water"),
         ("$%", "$", "River On The %Water"), ("%", "%", "River On The %Water"), ("", "", "River On The Water")]
tx, ty, rh = 84, PY+46, 26
x = tx
for name, w in cols:
    s.rect(x, ty, w, rh, NAVY, "#C4C5C5", 0, 0.8)
    s.t(x+w/2, ty+17, name, 12, "#FFFFFF", "middle", "700")
    x += w
for r, (ic, lf, ts) in enumerate(trace):
    y = ty + rh*(r+1)
    base = ic == ""
    x = tx
    for k, (name, w) in enumerate(cols):
        s.rect(x, y, w, rh, "#EEF6F1" if base else CARD, "#C4C5C5", 0, 0.8)
        if k == 0:
            s.t(x+w/2, y+18, str(r+1), 13, NAVY, "middle", "700")
        elif k == 1:
            if base:
                s.t(x+10, y+18, '""', 13, GREEN, weight="700", font=MONO)
            else:
                seg(x+10, y+18, [(ic[0], ORANGE, "700"), (ic[1:], SPILL, "400")], 13, 7.15)
        elif k == 2:
            if base:
                s.t(x+w/2, y+18, "–", 13, FADE, "middle")
            else:
                s.rect(x+w/2-12, y+4, 24, 18, HL, ORANGE, 3, 1)
                s.t(x+w/2, y+18, esc(lf), 13, NAVY, "middle", "700", font=MONO)
        elif k == 3:
            if base:
                s.t(x+10, y+18, esc(ts), 13, GREEN, weight="700", font=MONO)
            else:
                parts = []
                for ch in ts:
                    parts.append((ch, ORANGE if ch == lf else NAVY, "700" if ch == lf else "400"))
                seg(x+10, y+18, parts, 13, 7.15)
                if lf not in ts:
                    s.t(x+w-8, y+18, "not in the text", 10.5, FADE, "end", style="italic")
        else:
            if base:
                s.t(x+10, y+18, "Yes → return textString", 12.5, GREEN, weight="700")
            else:
                s.t(x+10, y+18, "No → call again", 12.5, GREY)
        x += w
# explanation tiles
TX = 818
tiles = [(ORANGE, "LEFT( illegalChars, 1 )", "the character this call removes"),
         (ORANGE, 'SUBSTITUTE( textString, …, "" )', "removes every occurrence of it"),
         (SPILL, "RIGHT( illegalChars, LEN( … ) - 1 )", "passes the rest to the next call")]
for i, (col, a, b) in enumerate(tiles):
    y = ty + i*46
    s.rect(TX, y, 304, 40, "#FAFAFA", None, 4)
    s.rect(TX, y, 4, 40, col)
    s.t(TX+14, y+16, esc(a), 12, col, weight="700", font=MONO)
    s.t(TX+14, y+32, b, 11.5, GREY)
y = ty + 3*46
s.rect(TX, y, 304, 70, "#EEF6F1", None, 4)
s.rect(TX, y, 4, 70, GREEN)
s.t(TX+14, y+17, "Base case:", 12.5, GREEN, weight="700")
s.t(TX+82, y+17, esc('illegalChars = ""'), 12, GREEN, weight="700", font=MONO)
s.t(TX+14, y+34, "the condition that ends the recursion. Nothing is", 11.5, NAVY)
s.t(TX+14, y+49, "left to remove, so REPLACECHARS returns textString", 11.5, NAVY)
s.t(TX+14, y+64, "instead of calling itself again.", 11.5, NAVY)

# ================= task 4: LAMBDA =================
LY = 424
s.rect(60, LY, 1080, 206, CARD, LIGHT)
s.num(86, LY+24, 4)
s.t(108, LY+30, "Write the LAMBDA", 17, weight="700")
s.t(270, LY+30, "Name Manager: REPLACECHARS", 12, GREY)
L = [
    [("= LAMBDA( textString, illegalChars,", NAVY, "400")],
    [("    IF( ", NAVY, "400"), ('illegalChars = ""', GREEN, "700"), (",", NAVY, "400")],
    [("        ", NAVY, "400"), ("textString", GREEN, "700"), (",", NAVY, "400")],
    [("        ", NAVY, "400"), ("REPLACECHARS(", PURPLE, "700")],
    [("            ", NAVY, "400"), ("SUBSTITUTE( textString, LEFT( illegalChars, 1 ), \"\" )", ORANGE, "700"), (",", NAVY, "400")],
    [("            ", NAVY, "400"), ("RIGHT( illegalChars, LEN( illegalChars ) - 1 )", SPILL, "700")],
    [("            ", NAVY, "400"), (")", PURPLE, "700"), (" ) )", NAVY, "400")],
]
notes = {1: ("← nothing left to remove?", GREEN), 2: ("← base case: return it", GREEN),
         3: ("← calls itself", PURPLE), 4: ("← that character removed", ORANGE),
         5: ("← the remaining characters", SPILL)}
for i, parts in enumerate(L):
    y = LY + 58 + i*20
    seg(84, y, parts, 12.5, 6.9)
    if i in notes:
        s.t(556, y, notes[i][0], 11.5, notes[i][1], weight="700")
# results table
RX = 712
s.t(RX, LY+48, "For the first row, then filled down:", 11.5, GREY)
s.t(RX, LY+64, "= REPLACECHARS( '⮓ Wrong Chars'!B3, '⮓ Wrong Chars'!D3 )", 11, NAVY, font=MONO)
rc = [("String", 146), ("Remove", 154), ("Output", 128)]
res = [("Brian Jones 206", "1234567890", "Brian Jones "), ("excel85", "abcdefghijklmnopqrstuvwxyz", "85"),
       ("River!@# On The %Water", "*!@#$%", "River On The Water")]
ry, rrh = LY+72, 25
x = RX
for name, w in rc:
    s.rect(x, ry, w, rrh, NAVY, "#C4C5C5", 0, 0.8)
    s.t(x+8, ry+17, name, 12, "#FFFFFF", weight="700")
    x += w
for r, row in enumerate(res):
    y = ry + rrh*(r+1)
    x = RX
    for k, ((name, w), v) in enumerate(zip(rc, row)):
        s.rect(x, y, w, rrh, "#EEF6F1" if k == 2 else CARD, "#C4C5C5", 0, 0.8)
        if k == 1:
            s.t(x+6, y+17, esc(v), 10.2, ORANGE, weight="700", font=MONO)
        else:
            s.t(x+6, y+17, esc(v), 11, GREEN if k == 2 else NAVY, weight="700" if k == 2 else "400", font=MONO)
        x += w
s.t(RX, ry + rrh*4 + 18, "Brian Jones keeps its trailing space: only the digits are removed.", 11, GREY)
s.t(60, 650, "Each call removes one character and passes the rest on, until nothing is left to remove.", 18, weight="700")
s.save(sys.argv[1])
