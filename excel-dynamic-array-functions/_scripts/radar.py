import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"
s = Svg(1200, 680, "The wedge trick: a 25 by 5 block-diagonal matrix where each KPI owns five rows of its own column, so each column becomes one flat-topped wedge on the radar")
s.header("Labs", "Excel dynamic array functions", "The wedge trick", 0,
         "A block-diagonal matrix turns five thin radar spikes into five flat-topped wedges.")
s.chip(60, 156, "= MAKEARRAY( 25, 5, LAMBDA( r, c, IF( INT( ( r - 1 ) / 5 ) + 1 = c, ABS( INDEX( tblKPI[Selected Comp], c ) ), 0 ) ) )")
KPI = ["%VA", "%CSW", "%C2S", "%NDM", "%OH"]
VAL = [.1358, .0083, .0144, .1219, .0404]
COL = [ORANGE, SPILL, GREEN, "#8C6BB1", "#70706F"]
# ---------- left: matrix ----------
LX, LY, LW, LH = 60, 204, 470, 412
s.rect(LX, LY, LW, LH, CARD, LIGHT)
s.t(LX+20, LY+28, "t_srs_sel: 25 rows × 5 columns", 15, weight="700")
gx, gy, cw, rh = LX+132, LY+64, 62, 12.4
for c in range(5):
    s.rect(gx+c*cw, gy-22, cw, 20, COL[c], None, 0)
    s.t(gx+c*cw+cw/2, gy-8, KPI[c], 11, "#FFFFFF", "middle", "700")
for r in range(25):
    b = r // 5
    for c in range(5):
        on = (b == c)
        s.add(f'<rect x="{gx+c*cw}" y="{gy+r*rh:.1f}" width="{cw}" height="{rh:.1f}" fill="{COL[c] if on else CARD}" fill-opacity="{0.28 if on else 1}" stroke="{LIGHT}" stroke-width="0.6"/>')
        txt = f"{VAL[c]*100:.1f}%" if on else "0"
        s.t(gx+c*cw+cw-6, f"{gy+r*rh+rh-2.6:.1f}", txt, 9.5, NAVY if on else FADE, "end", "700" if on else "400")
for b in range(5):
    y0 = gy + b*5*rh
    s.add(f'<path d="M{gx-8} {y0+2:.1f} h-5 V{y0+5*rh-2:.1f} h5" fill="none" stroke="{COL[b]}" stroke-width="1.6"/>')
    s.t(gx-18, f"{y0+5*rh/2-1:.1f}", f"rows {b*5+1}–{b*5+5}", 11, NAVY, "end", "700")
    s.t(gx-18, f"{y0+5*rh/2+12:.1f}", f"KPI {b+1} block", 10, GREY, "end")
s.t(LX+20, LY+LH-12, "INT( ( r - 1 ) / 5 ) + 1 = c  →  non-zero only in its own block", 11, GREY, font=MONO)
# ---------- arrow ----------
s.add(f'<path d="M{LX+LW+10} {LY+200} H{LX+LW+58}" stroke="{GREY}" stroke-width="2" marker-end="url(#ah)"/>')
s.t(LX+LW+34, LY+180, "1 column", 11, GREY, "middle", "700"); s.t(LX+LW+34, LY+224, "= 1 series", 11, GREY, "middle", "700")
# ---------- right: radar ----------
RX, RY, RW, RH = 600, 204, 540, 412
s.rect(RX, RY, RW, RH, CARD, LIGHT)
s.t(RX+20, RY+28, "Filled radar, 25 categories", 15, weight="700")
cx, cy, R = RX+250, RY+208, 122
def pt(a, r): return cx + r*math.sin(math.radians(a)), cy - r*math.cos(math.radians(a))
for k in (1/3, 2/3, 1): s.add(f'<circle cx="{cx}" cy="{cy}" r="{R*k:.1f}" fill="none" stroke="{LIGHT}"/>')
for j in range(25):
    x2, y2 = pt(j*14.4, R); s.add(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{LIGHT}" stroke-width="{1.2 if j % 5 == 0 else 0.5}"/>')
for c in range(5):
    r = max(VAL[c]/0.14*R, 4)
    pts = [(cx, cy)] + [pt(c*72 + j*14.4, r) for j in range(5)]
    s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{COL[c]}" fill-opacity=".35" stroke="{COL[c]}" stroke-width="1.8" stroke-linejoin="round"/>')
    for a, b in pts[1:]: s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="2.6" fill="{COL[c]}"/>')
    lx, ly = pt(c*72 + 28.8, R + 20)
    anc = "middle" if c in (0, 2) else ("start" if c == 1 else "end")
    if c == 0: anc = "start"
    s.t(f"{lx:.1f}", f"{ly + (12 if c == 2 else 4):.1f}", KPI[c], 13, COL[c], anc, "700")
# spike vs wedge inset
ix, iy = RX+430, RY+80
s.t(ix, iy, "1 point per KPI", 11, GREY, weight="700")
s.add(f'<path d="M{ix+10} {iy+60} L{ix+30} {iy+14} L{ix+50} {iy+60}" fill="none" stroke="{FADE}" stroke-width="1.8"/>')
s.t(ix+30, iy+78, "a spike", 11, GREY, "middle")
iy2 = iy + 120
s.t(ix, iy2, "5 points per KPI", 11, GREY, weight="700")
cx2, cy2 = ix+30, iy2+66
pp = [(cx2 + 50*math.sin(math.radians(a)), cy2 - 50*math.cos(math.radians(a))) for a in (-28.8, -14.4, 0, 14.4, 28.8)]
s.add('<polygon points="' + f"{cx2},{cy2} " + " ".join(f"{a:.1f},{b:.1f}" for a, b in pp) + f'" fill="{ORANGE}" fill-opacity=".35" stroke="{ORANGE}" stroke-width="1.8" stroke-linejoin="round"/>')
s.t(ix+30, iy2+84, "a wedge", 11, GREY, "middle")
s.t(RX+20, RY+RH-12, "The 20 zero points of each series sit at the centre, so wedges never overlap.", 11, GREY)
s.t(60, 650, "Each KPI owns one block of rows, so each series draws one wedge on its own axis.", 18, weight="700")
s.save(sys.argv[1])
