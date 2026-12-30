import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
s = Svg(1200, 680, "Appendix: a cheat sheet with every function of the training grouped by part and marked TABLE or SCALAR VALUE, and a practice template with Data, PasteZone and Practice sheets plus a checklist")
s.header("Appendix", "Excel dynamic array functions", "Take-home references", 0,
         "Two things to keep after the training: a one-page cheat sheet and a practice template for your own data.")
def pill(x, y, kind):
    txt, fill, w = {"T": ("T", BLUE, 22), "S": ("S", HL, 22), "TS": ("T/S", "#E3E3E3", 34)}[kind]
    s.rect(x - w, y - 14, w, 19, fill, None, 9.5)
    s.t(x - w/2, y, txt, 12, NAVY, "middle", "700")
# ---------- left: cheat sheet ----------
LX, LY, LW, LH = 60, 172, 680, 420
s.rect(LX, LY, LW, LH, CARD, LIGHT)
s.num(LX+26, LY+30, 1, 12)
s.t(LX+48, LY+36, "Cheat sheet", 18, weight="700")
s.t(LX+160, LY+36, "every function: syntax and a worked example, on one page", 13, GREY)
s.rect(LX+20, LY+54, LW-40, 30, "#F6F6F6", None, 4)
s.t(LX+34, LY+74, "B9#", 14, SPILL, weight="700", font=MONO)
s.t(LX+72, LY+74, "the spill operator: the full, current spill range of the formula in B9", 13, NAVY)
parts = [("Filtering", "&amp; sorting", [("UNIQUE","T"),("SORT","T"),("SORTBY","T"),("FILTER","T"),("LET","TS")]),
         ("Reshaping", "&amp; combining", [("VSTACK","T"),("HSTACK","T"),("TRIMRANGE","T"),("CHOOSECOLS","T"),("CHOOSEROWS","T"),("TOROW","T"),("TOCOL","T")]),
         ("Text processing", "&amp; iteration", [("TEXTSPLIT","T"),("TEXTJOIN","S*"),("MAP","T"),("SCAN","T"),("MAKEARRAY","T")]),
         ("Custom functions", "&amp; reporting", [("LAMBDA","TS"),("REDUCE","S"),("GROUPBY","T"),("PIVOTBY","T")])]
CW = 160
for i, (a, b, fns) in enumerate(parts):
    x = LX + 20 + i*CW
    s.rect(x, LY+100, CW-10, 62, NAVY, None, 4)
    s.t(x+12, LY+118, f"Part {i+1}", 11, ORANGE, weight="700")
    s.t(x+12, LY+136, a, 13, "#FFFFFF", weight="700")
    s.t(x+12, LY+153, b, 13, "#FFFFFF")
    for j, (fn, k) in enumerate(fns):
        y = LY + 192 + j*28
        if j % 2 == 0: s.rect(x, y-18, CW-10, 26, "#FAFAFA")
        if k == "S*":
            s.t(x+10, y, fn, 13, FADE, font=MONO); s.t(x+10+len(fn)*7.3+6, y, "companion", 11, FADE, style="italic")
        else:
            s.t(x+10, y, fn, 13, NAVY, weight="700", font=MONO); pill(x+CW-18, y, k)
# legend
ly = LY + LH - 22
pill(LX+42, ly, "T"); s.t(LX+48, ly, "returns a TABLE (spills)", 12, GREY)
pill(LX+232, ly, "S"); s.t(LX+238, ly, "returns a SCALAR VALUE", 12, GREY)
pill(LX+432, ly, "TS"); s.t(LX+438, ly, "LAMBDA, LET: either, by the calculation", 12, GREY)
# ---------- right: practice template ----------
RX, RY, RW, RH = 770, 172, 370, 420
s.rect(RX, RY, RW, RH, CARD, LIGHT)
s.num(RX+26, RY+30, 2, 12)
s.t(RX+48, RY+36, "Practice template", 18, weight="700")
s.t(RX+20, RY+62, "the case-study workbook, on your own data", 13, GREY)
# three sheets
SW = 104
for i, (name, note) in enumerate([("Data", "tblData"), ("PasteZone", "B3:H1000"), ("Practice", "1 formula / prompt")]):
    x = RX + 20 + i*(SW+9); y = RY + 80
    s.rect(x, y, SW, 92, "#FAFAFA", LIGHT, 3)
    if i == 0:
        for r in range(5):
            for c in range(4):
                s.rect(x+10+c*21, y+10+r*12, 21, 12, NAVY if r == 0 else CARD, LIGHT)
        s.rect(x+10, y+10, 84, 60, "none", GREEN, 0, 1.4)
    elif i == 1:
        for r in range(3):
            for c in range(4):
                s.rect(x+10+c*21, y+10+r*12, 21, 12, CARD, LIGHT)
        s.add(f'<rect x="{x+10}" y="{y+46}" width="84" height="26" fill="none" stroke="{FADE}" stroke-dasharray="3 3"/>')
        s.t(x+52, y+63, "blank rows", 10, FADE, "middle", style="italic")
    else:
        for r in range(3):
            s.t(x+10, y+24+r*20, "fx", 11, GREY, style="italic")
            s.rect(x+28, y+15+r*20, 66, 12, BLUE, None, 2)
    s.t(x+SW/2, y+86, note, 11, GREY, "middle", font=MONO if i < 2 else None)
    # sheet tab
    s.rect(x+8, y+92, SW-16, 22, CARD if i else "#FFFFFF", LIGHT)
    if i == 0: s.rect(x+8, y+110, SW-16, 4, GREEN)
    s.t(x+SW/2, y+108, name, 12, NAVY, "middle", "700")
# checklist
cy = RY + 232
s.t(RX+20, cy, "Practice checklist", 14, weight="700")
s.t(RX+RW-92, cy, "spills", 11, GREY, "middle"); s.t(RX+RW-40, cy, "+ 1 row", 11, GREY, "middle")
for i, (p, n) in enumerate([("Part 1", 7), ("Part 2", 5), ("Part 3", 4), ("Part 4", 5)]):
    y = cy + 28 + i*26
    s.t(RX+20, y, p, 13, NAVY, weight="700"); s.t(RX+76, y, f"{n} prompts", 13, GREY)
    for cx in (RX+RW-92, RX+RW-40):
        s.rect(cx-8, y-12, 16, 16, CARD, GREY, 2)
        if i < 2 or (i == 2 and cx < RX+RW-60):
            s.add(f'<path d="M{cx-5} {y-4} l4 4 l7 -9" fill="none" stroke="{ORANGE}" stroke-width="2.2"/>')
# pass test
s.rect(RX+20, RY+RH-62, RW-40, 46, HL, None, 4)
s.t(RX+34, RY+RH-42, "The pass test for every prompt:", 12, GREY)
s.t(RX+34, RY+RH-24, "add a row to tblData, does the spill grow?", 13, NAVY, weight="700")
s.t(60, 650, "Look a function up on the cheat sheet, then practice it until the spill grows on its own.", 18, weight="700")
s.save(sys.argv[1])
