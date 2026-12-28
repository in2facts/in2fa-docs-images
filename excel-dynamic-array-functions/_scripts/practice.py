import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; RED = "#C0392B"; GREEN = "#217346"
s = Svg(1200, 680, "Practice template: a generic tblData schema with the functions each column feeds, and the pass test: add a row and the spill grows on its own")
s.header("Appendix", "Excel dynamic array functions", "Practice template", 0,
         "Map your own data onto six generic columns, then test every formula with one new row.")
def cell(x, y, w, h, txt="", fill=CARD, color=NAVY, weight="400", anchor="start", size=12, stroke=LIGHT, mono=False):
    s.rect(x, y, w, h, fill, stroke)
    if txt:
        tx = x+8 if anchor == "start" else x+w-8
        s.t(tx, y+h/2+4, txt, size, color, anchor, weight, font=MONO if mono else None)
# ---------- left: schema ----------
LX, LY, LW, LH = 60, 166, 680, 430
s.rect(LX, LY, LW, LH, CARD, LIGHT)
s.num(LX+26, LY+28, 1, 12)
s.t(LX+48, LY+34, "tblData", 18, weight="700", font=MONO)
s.t(LX+128, LY+34, "one Excel Table on the Data sheet, any row-based dataset", 13, GREY)
cols = [("Date", "a date per row", "", ["SORT", "FILTER"], ["05/01", "12/01", "19/01"], "start"),
        ("Category", "region, department,", "cost center, ...", ["UNIQUE", "GROUPBY", "PIVOTBY"], ["North", "South", "North"], "start"),
        ("Subcategory", "product, project,", "supplier, ...", ["PIVOTBY", "CHOOSECOLS"], ["Laptop", "Mouse", "Desk"], "start"),
        ("Owner", "person or team", "responsible", ["UNIQUE", "SORTBY"], ["Ann", "Bert", "Ann"], "start"),
        ("Quantity", "a numeric", "driver", ["MAP", "SCAN"], ["2", "10", "1"], "end"),
        ("Amount", "the value to", "aggregate", ["FILTER", "GROUPBY", "REDUCE"], ["2400", "250", "1200"], "end")]
CW, TX, TY = 106, LX+22, LY+56
for i, (name, r1, r2, fns, vals, anc) in enumerate(cols):
    x = TX + i*CW
    cell(x, TY, CW, 28, name, NAVY, "#FFFFFF", "700", stroke=NAVY, size=13)
    for r, v in enumerate(vals):
        cell(x, TY+28+r*24, CW, 24, v, CARD if r % 2 == 0 else "#FAFAFA", anchor=anc, size=12)
    s.t(x+8, TY+148, r1, 12, GREY); s.t(x+8, TY+164, r2, 12, GREY)
    for j, f in enumerate(fns):
        w = len(f)*7.3+14
        s.rect(x+6, TY+204+j*30, w, 24, BLUE, None, 4)
        s.t(x+13, TY+221+j*30, f, 12, NAVY, font=MONO)
s.rect(TX, TY, CW*6, 100, "none", GREEN, 0, 1.6)
s.t(TX-4, TY+120, "", 1)
s.add(f'<line x1="{TX}" y1="{TY+112}" x2="{TX+CW*6}" y2="{TY+112}" stroke="{LIGHT}"/>')
s.t(TX+8, TY+128, "ROLE", 11, FADE, weight="700"); s.t(TX+8, TY+194, "USED BY", 11, FADE, weight="700")
s.rect(LX+22, LY+LH-50, LW-44, 34, HL, None, 4)
s.t(LX+36, LY+LH-28, "Your own columns? Keep their number and order, and every Solution formula keeps working.", 13, NAVY, weight="700")
# ---------- right: pass test ----------
RX, RY, RW, RH = 770, 166, 370, 430
s.rect(RX, RY, RW, RH, CARD, LIGHT)
s.num(RX+26, RY+28, 2, 12)
s.t(RX+48, RY+34, "The pass test", 18, weight="700")
s.t(RX+20, RY+60, "= SORT( tblData[Amount], , -1 )", 13, NAVY, font=MONO)
def group(x, label, src, out, newv=None):
    s.t(x, RY+92, label, 13, NAVY, weight="700")
    s.t(x, RY+112, "Amount", 11, GREY); s.t(x+84, RY+112, "spill", 11, SPILL, weight="700")
    for r, v in enumerate(src):
        cell(x, RY+120+r*24, 72, 24, v, HL if v == newv else CARD, anchor="end", size=12, stroke=GREEN if False else LIGHT)
    s.rect(x, RY+120, 72, len(src)*24, "none", GREEN, 0, 1.4)
    for r, v in enumerate(out):
        cell(x+84, RY+120+r*24, 72, 24, v, HL if v == newv else CARD, anchor="end", size=12)
    s.rect(x+84, RY+120, 72, len(out)*24, "none", SPILL, 0, 1.6)
group(RX+20, "before", ["2400", "250", "1200"], ["2400", "1200", "250"])
group(RX+200, "after", ["2400", "250", "1200", "1800"], ["2400", "1800", "1200", "250"], "1800")
s.add(f'<path d="M{RX+180} {RY+170} H{RX+194}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(RX+200, RY+236, "+ 1 new row", 12, ORANGE, weight="700")
# verdicts
vy = RY + 266
s.add(f'<circle cx="{RX+32}" cy="{vy}" r="11" fill="{GREEN}"/><path d="M{RX+26} {vy} l4 4 l7 -8" fill="none" stroke="#FFFFFF" stroke-width="2.2"/>')
s.t(RX+52, vy+5, "The spill grew on its own: pass.", 13, NAVY, weight="700")
s.add(f'<circle cx="{RX+32}" cy="{vy+40}" r="11" fill="{RED}"/><path d="M{RX+27} {vy+35} l10 10 M{RX+37} {vy+35} l-10 10" stroke="#FFFFFF" stroke-width="2.2"/>')
s.t(RX+52, vy+45, "It did not? Look for:", 13, NAVY, weight="700")
s.t(RX+52, vy+68, "a hard-coded range", 12, GREY); s.t(RX+178, vy+68, "A1:A50", 12, RED, weight="700", font=MONO)
s.t(RX+52, vy+88, "a typed value instead of a calculated one", 12, GREY)
s.t(RX+52, vy+114, "Fix: refer to", 12, GREY); s.t(RX+132, vy+114, "tblData[...]", 12, SPILL, weight="700", font=MONO)
s.t(RX+232, vy+114, "or", 12, GREY); s.t(RX+250, vy+114, "B5#", 12, SPILL, weight="700", font=MONO)
s.t(60, 650, "Your data, the same columns, one new row: the test for every prompt on the checklist.", 18, weight="700")
s.save(sys.argv[1])
