import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
COL = [ORANGE, SPILL, GREEN, "#8C6BB1", "#70706F"]
s = Svg(1200, 680, "Common errors and fixes in the radar lab: NAME error, frozen chart range, blank radar, inward wedges, wrong-sheet names and off-by-one blocks, each with its cause and fix")
s.header("Labs", "Excel dynamic array functions", "Common errors &amp; fixes", 0,
         "Six things that go wrong in the radar lab: what you see, why it happens, and how to fix it.")
CW, CH = 346, 212
POS = [(60 + c*(CW+21), 166 + r*(CH+14)) for r in range(2) for c in range(3)]
def card(i, title, cause, fix):
    x, y = POS[i]
    s.rect(x, y, CW, CH, CARD, LIGHT)
    s.add(f'<circle cx="{x+22}" cy="{y+26}" r="12" fill="{RED}"/>'); s.t(x+22, y+31, str(i+1), 13, "#FFFFFF", "middle", "700")
    s.t(x+42, y+31, title, 14, NAVY, weight="700")
    s.t(x+16, y+148, "Cause", 11, RED, weight="700"); s.t(x+62, y+148, cause[0], 12, NAVY)
    if len(cause) > 1: s.t(x+62, y+164, cause[1], 12, NAVY)
    s.t(x+16, y+186, "Fix", 11, GREEN, weight="700"); s.t(x+62, y+186, fix[0], 12, NAVY, weight="700")
    if len(fix) > 1: s.t(x+62, y+202, fix[1], 12, NAVY, weight="700", font=MONO if i in (4, 5) else None)
    return x, y
def cellbox(x, y, w, txt, color=NAVY, fill=CARD, mono=True, weight="700"):
    s.rect(x, y, w, 28, fill, LIGHT); s.t(x+w/2, y+19, txt, 13, color, "middle", weight, font=MONO if mono else None)
def arrow(x1, x2, y): s.add(f'<path d="M{x1} {y} H{x2}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
# 1
x, y = card(0, "#NAME? on MAKEARRAY or HSTACK", ["Excel version too old"], ["Use Microsoft 365 or Excel 2024+"])
s.t(x+16, y+80, "= MAKEARRAY( 2, 2, … )", 12, NAVY, font=MONO); arrow(x+190, x+222, y+76); cellbox(x+230, y+62, 92, "#NAME?", RED)
s.t(x+16, y+112, "the function is unknown to this Excel", 11, GREY, style="italic")
# 2
x, y = card(1, "Chart freezes to a static range", ["You typed A1# into a", "SERIES box"], ["Wrap the spill in a named range", "and reference the name"])
s.t(x+16, y+74, "typed", 11, GREY); s.t(x+16, y+92, "$B$63#", 13, NAVY, weight="700", font=MONO)
arrow(x+80, x+112, y+88); s.t(x+120, y+74, "stored", 11, GREY); s.t(x+120, y+92, "$B$63:$B$87", 13, RED, weight="700", font=MONO)
s.t(x+16, y+118, "new rows are not followed", 11, GREY, style="italic")
# 3
x, y = card(2, "Radar blank after going in-memory", ["Stale series binding"], ["Re-enter the SERIES formula", "(see the C4 gotcha)"])
cx, cy = x+60, y+90
for k in (.5, 1): s.add(f'<circle cx="{cx}" cy="{cy}" r="{30*k}" fill="none" stroke="{LIGHT}"/>')
for j in range(5):
    a = math.radians(j*72); s.add(f'<line x1="{cx}" y1="{cy}" x2="{cx+30*math.sin(a):.1f}" y2="{cy-30*math.cos(a):.1f}" stroke="{LIGHT}"/>')
s.t(x+110, y+86, "an empty grid, although", 12, GREY); s.t(x+110, y+102, "every name is correct", 12, GREY)
# 4
x, y = card(3, "Wedges point inward or look wrong", ["Missing ABS on negative KPIs"], ["Wrap KPI values in ABS( … )"])
cellbox(x+16, y+62, 96, "-8.34%", RED); arrow(x+120, x+150, y+76)
s.t(x+158, y+80, "ABS", 12, NAVY, weight="700", font=MONO); arrow(x+188, x+218, y+76); cellbox(x+226, y+62, 96, "8.34%", GREEN)
s.t(x+16, y+118, "a radar plots distance from the centre", 11, GREY, style="italic")
# 5
x, y = card(4, "Names reference the wrong sheet", ["A bare name is resolved against", "the active sheet"], ["Fully qualify every reference:", "'Solution'!name"])
s.t(x+16, y+74, "bare", 11, GREY); s.t(x+16, y+92, "=t_kpis", 13, RED, weight="700", font=MONO)
arrow(x+100, x+132, y+88); s.t(x+140, y+74, "qualified", 11, GREY); s.t(x+140, y+92, "='Solution'!t_kpis", 13, GREEN, weight="700", font=MONO)
# 6
x, y = card(5, "Off-by-one in the blocks", ["Wrong divisor in the INT test"], ["Divide by v_n_pts:", "INT( ( r - 1 ) / v_n_pts ) + 1"])
for k, (lab, shift, col) in enumerate([("÷ 4", 1, RED), ("÷ 5", 0, GREEN)]):
    yy = y + 62 + k*30
    s.t(x+16, yy+15, lab, 11, col, weight="700")
    for r in range(15):
        b = (r // 4) % 5 if shift else r // 5
        s.add(f'<rect x="{x+60+r*17}" y="{yy+2}" width="15" height="18" rx="2" fill="{COL[b]}" fill-opacity=".55"/>')
s.t(x+16, y+126, "with v_n_pts = 5, each block must hold exactly 5 rows", 11, GREY, style="italic")
s.t(60, 650, "Most of these fail silently: check each checkpoint before moving on to the next step.", 18, weight="700")
s.save(sys.argv[1])
