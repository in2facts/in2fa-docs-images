import sys; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; XL = "#217346"; HL = "#FDE9DC"
s = Svg(1200, 680, "LAMBDA anatomy and lifecycle: test it in a cell, name it in the Name Manager, use it like a built-in function")
s.header("Custom functions &amp; reporting", "Excel dynamic array functions", "LAMBDA: your own Excel function", 0,
         "Parameters plus a calculation, given a name: no VBA needed.")
# anatomy
FX, FY, CW = 60, 206, 13.2
s.t(FX, FY, "= LAMBDA( revenue, revenue * 0.05 )", 24, NAVY, weight="700", font=MONO)
def brace(i0, i1, col, label, sub):
    x0, x1 = FX+i0*CW, FX+i1*CW
    s.add(f'<path d="M{x0} {FY+10} v6 H{x1} v-6" fill="none" stroke="{col}" stroke-width="2"/>')
    s.t((x0+x1)/2, FY+36, label, 13, col, "middle", "700"); s.t((x0+x1)/2, FY+54, sub, 12, GREY, "middle")
brace(10, 17, ORANGE, "parameter", "a name for the input")
brace(19, 33, SPILL, "calculation", "what it returns, always last")
s.t(640, FY+0, "Any number of parameters, each one a name you", 13, GREY)
s.t(640, FY+20, "use inside the calculation like a cell reference.", 13, GREY)
s.t(640, FY+46, "The last argument is always the calculation.", 13, NAVY, weight="700")
# three cards
CY, CWD, CH = 292, 340, 262
def card(x, n, title):
    s.rect(x, CY, CWD, CH, CARD, LIGHT); s.num(x+24, CY+28, n, 12); s.t(x+46, CY+33, title, 15, weight="700")
def cell(x, y, w, v, bold=False, outline=None):
    s.rect(x, y, w, 28, CARD, LIGHT); s.t(x+w-10, y+19, v, 13, NAVY, "end", "700" if bold else "400")
    if outline: s.rect(x, y, w, 28, "none", outline, 0, 1.6)
def arrow(x1, x2, y): s.add(f'<path d="M{x1} {y} H{x2}" fill="none" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
# 1 test
X = 60; card(X, "1", "Test it in a cell")
s.t(X+24, CY+76, "= LAMBDA( x, x * 2 )( 5 )", 14, NAVY, weight="700", font=MONO)
s.t(X+24, CY+100, "the extra ( 5 ) calls it straight away", 12, GREY)
arrow(X+24, X+120, CY+150); cell(X+130, CY+136, 90, "10", True, SPILL)
s.t(X+24, CY+206, "Handy to check the logic,", 12, GREY)
s.t(X+24, CY+224, "but not reusable yet.", 12, GREY)
# 2 name
X = 430; card(X, "2", "Name it in the Name Manager")
s.rect(X+24, CY+58, 292, 150, "#F6F6F6", LIGHT)
s.rect(X+24, CY+58, 292, 26, XL); s.t(X+36, CY+76, "New Name", 12, "#FFFFFF", weight="700")
s.t(X+36, CY+112, "Name:", 12, GREY); s.rect(X+110, CY+96, 194, 26, CARD, LIGHT); s.t(X+118, CY+113, "Bonus", 13, NAVY, weight="700")
s.t(X+36, CY+152, "Refers to:", 12, GREY)
s.rect(X+36, CY+162, 268, 30, CARD, ORANGE, 0, 1.4); s.t(X+44, CY+182, "=LAMBDA( revenue, revenue * 0.05 )", 11.5, NAVY, font=MONO)
s.t(X+24, CY+232, "Formulas → Name Manager → New", 12, GREY)
# 3 use
X = 800; card(X, "3", "Use it like a built-in function")
s.t(X+24, CY+76, "= Bonus( 2850 )", 14, NAVY, weight="700", font=MONO)
arrow(X+180, X+226, CY+71); cell(X+234, CY+57, 82, "142.50", True, SPILL)
s.t(X+24, CY+122, "= Bonus( CHOOSECOLS( B5#, 3 ) )", 13, NAVY, weight="700", font=MONO)
s.t(X+24, CY+144, "array-aware: one result per row", 12, GREY)
for k, v in enumerate(["285.00", "237.50", "190.00"]): cell(X+24, CY+156+k*28, 90, v)
s.rect(X+24, CY+156, 90, 84, "none", SPILL, 0, 1.6)
s.t(X+130, CY+186, "anywhere in the workbook,", 12, GREY)
s.t(X+130, CY+204, "just like SUM or FILTER", 12, GREY)
arrow(60+CWD+6, 430-6, CY+CH/2); arrow(430+CWD+6, 800-6, CY+CH/2)
# recursion band
s.rect(60, 572, 1080, 40, HL)
s.t(84, 597, "A named LAMBDA can even call itself: recursive functions without a single line of VBA.", 14, NAVY)
s.t(60, 656, "Write the logic once, give it a name, and call it like any Excel function.", 18, weight="700")
s.returns("TABLE or SCALAR VALUE", y=140)
s.save(sys.argv[1])
