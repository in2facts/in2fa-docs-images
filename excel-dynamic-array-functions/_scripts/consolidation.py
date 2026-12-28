import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"
s = Svg(1200, 680, "Consolidation pipeline: four sources stacked into the named formula Data, which feeds three reports")
s.header("Reshaping &amp; combining", "Excel dynamic array functions", "Case study: one dataset from four sources", 0,
         "Stack the sources once in a named formula, then build every report on top of Data.")
def arrow(d, color=GREY): s.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6" marker-end="url(#ah)"/>')
# sources
SX, SW, SH = 60, 220, 54
srcs = [("tblNorth", "North sheet · 8 rows", NAVY, 196), ("tblSouth", "South sheet · 7 rows", ORANGE, 266),
        ("tblEast", "East sheet · 6 rows", GREY, 336), ("PasteZone!B3:H1000", "pasted by hand · 998 rows", "#A9AAAA", 436)]
s.t(SX, 182, "Sources", 13, GREY, weight="700")
for name, sub, col, y in srcs:
    s.rect(SX, y, SW, SH, CARD, LIGHT); s.rect(SX, y, 5, SH, col)
    s.t(SX+18, y+23, name, 13, NAVY, weight="700", font=MONO); s.t(SX+18, y+42, sub, 12, GREY)
# step 2: TRIMRANGE
TX, TW = 310, 150
ty = 436
s.rect(TX, ty, TW, SH, CARD, ORANGE, 6, 1.4)
s.num(TX+20, ty+27, "2", 11)
s.t(TX+38, ty+23, "TRIMRANGE", 13, NAVY, weight="700"); s.t(TX+38, ty+42, "keeps 3 rows", 12, GREY)
arrow(f"M{SX+SW+4} {ty+27} H{TX-6}")
# step 1: VSTACK
VX, VY, VW, VH = 500, 236, 110, 264
s.rect(VX, VY, VW, VH, CARD, ORANGE, 6, 1.4)
s.num(VX+VW/2, VY+30, "1", 12)
s.t(VX+VW/2, VY+VH/2+5, "VSTACK", 15, NAVY, "middle", "700")
s.t(VX+VW/2, VY+VH/2+25, "8 + 7 + 6 + 3", 12, GREY, "middle")
for name, sub, col, y in srcs[:3]:
    m = y+SH/2; t = VY+60+(y-196)*0.9
    arrow(f"M{SX+SW+4} {m} C {SX+SW+100} {m}, {VX-80} {t}, {VX-6} {t}")
arrow(f"M{TX+TW+4} {ty+27} C {TX+TW+24} {ty+27}, {VX-30} {VY+VH-40}, {VX-6} {VY+VH-40}")
# step 3: Data
DX, DY, DW, DH = 640, 300, 170, 136
s.rect(DX, DY, DW, DH, CARD, SPILL, 6, 2)
s.num(DX+22, DY+24, "3", 12)
s.t(DX+DW/2, DY+68, "Data", 24, NAVY, "middle", "700", MONO)
s.t(DX+DW/2, DY+92, "named formula", 13, GREY, "middle")
s.t(DX+DW/2, DY+114, "24 rows × 7 columns", 12, NAVY, "middle", "700")
arrow(f"M{VX+VW+4} {DY+DH/2} H{DX-6}")
# outputs
OX, OW = 852, 288
outs = [("4", "Compact overview", "CHOOSECOLS( Data, 1, 2, 3, 7 )", ["Date · Region · Salesperson · Revenue"], 196, 92),
        ("5", "First or last rows", "CHOOSEROWS( Data, -3, -2, -1 )", ["the last 3 rows, however long Data is"], 304, 92),
        ("6", "Products sold", "SORT( UNIQUE( CHOOSECOLS( Data, 4 ) ) )", ["Docking Station · Keyboard · Laptop", "Monitor · Mouse · Webcam"], 412, 112)]
s.t(OX, 182, "Reports", 13, GREY, weight="700")
for n, title, f, lines, y, h in outs:
    s.rect(OX, y, OW, h, CARD, LIGHT)
    s.num(OX+22, y+24, n, 11)
    s.t(OX+42, y+29, title, 15, NAVY, weight="700")
    mono = "(" in f
    s.t(OX+18, y+54, f, 12, NAVY, weight="700", font=MONO if mono else None)
    for k, l in enumerate(lines): s.t(OX+18, y+76+k*18, l, 12, GREY)
    arrow(f"M{DX+DW+4} {DY+DH/2} C {DX+DW+30} {DY+DH/2}, {OX-30} {y+h/2}, {OX-6} {y+h/2}", SPILL)
# growth note
s.rect(60, 548, 1080, 56, "#FDE9DC")
s.t(84, 582, "Add a row to any regional table or paste one into the PasteZone: Data and every report grow at once, no formula to edit.", 14, NAVY)
s.t(60, 650, "One place assembles the data; every report reads from Data.", 18, weight="700")
s.save(sys.argv[1])
