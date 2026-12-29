import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 680, "Stage C: every name is redefined as a self-contained formula, the spilled cells are cleared so only the D20 input remains, and the chart must be re-bound to render the cell-less names")
s.header("Labs", "Excel dynamic array functions", "Stage C: go 100% in-memory", 0,
         "Each name now computes its array instead of pointing at cells; only tblKPI and v_n_pts remain as inputs.")
# ---------- left: name definitions ----------
LX, LY, LW, LH = 60, 166, 640, 436
s.rect(LX, LY, LW, LH, CARD, LIGHT)
s.t(LX+20, LY+30, "C1–C2  Name Manager: from pointing to computing", 15, weight="700")
hx, hy = LX+20, LY+46
s.rect(hx, hy, LW-40, 22, "#EDEDED")
for x, t in [(hx+8, "Name"), (hx+150, "Stage B"), (hx+292, "Stage C definition")]: s.t(x, hy+15, t, 11, GREY, weight="700")
rows = [("t_summary", "new", "= HSTACK( tblKPI[KPI], …, ∆pp labels )", "n"),
        ("t_kpis", "Solution!$B$20#", "= CHOOSECOLS( t_summary, 1 )", "c"),
        ("t_donut_labels", "…( $B$5#, 5 )", "= CHOOSECOLS( t_summary, 5 )", "c"),
        ("t_srs_avg", "Solution!$B$32#", "= MAKEARRAY( v_tot_pts, v_n_meas, … )", "c"),
        ("t_srs_sel", "Solution!$G$32#", "= MAKEARRAY( v_tot_pts, v_n_meas, … )", "c"),
        ("t_srs_donut", "Solution!$M$63#", "= --( t_kpis = t_kpis )", "c"),
        ("v_n_pts", "new", "= Solution!$D$20", "i"),
        ("v_n_meas", "new", "= ROWS( t_summary )", "n"),
        ("v_tot_pts", "new", "= v_n_pts * v_n_meas", "n"),
        ("t_avg_* , t_sel_*", "unchanged", "= INDEX( t_srs_avg, , n )", "u")]
for i, (n, old, new, k) in enumerate(rows):
    y = hy + 22 + i*34
    if i % 2: s.rect(hx, y, LW-40, 34, "#FAFAFA")
    s.t(hx+8, y+22, n, 12, NAVY, weight="700", font=MONO)
    if k == "c":
        s.t(hx+150, y+22, old, 11, FADE, font=MONO)
        w = len(old)*6.05
        s.add(f'<line x1="{hx+150}" y1="{y+18}" x2="{hx+150+w:.0f}" y2="{y+18}" stroke="{FADE}" stroke-width="1.2"/>')
    else:
        s.t(hx+150, y+22, old, 11, GREEN if k == "i" else FADE, style="italic")
    if k == "i":
        s.rect(hx+286, y+6, 248, 22, GREEN, None, 4); s.add(f'<rect x="{hx+286}" y="{y+6}" width="248" height="22" rx="4" fill="#FFFFFF" fill-opacity=".82"/>')
    s.t(hx+292, y+22, new, 11.5, GREY if k == "u" else NAVY, font=MONO)
s.t(hx, LY+LH-16, "t_avg_* and t_sel_* follow by name: they return the in-memory values at once.", 12, GREY)
# ---------- right top: the sheet ----------
RX, RW = 720, 420
s.rect(RX, 166, RW, 236, CARD, LIGHT)
s.t(RX+20, 196, "C3  The Solution sheet: cleared", 15, weight="700")
gx, gy, cw, rh = RX+44, 212, 28, 10
letters = "ABCDEFGHIJKLM"
for c in range(13): s.t(gx+c*cw+cw/2, gy+10, letters[c], 9, FADE, "middle")
for r in range(14):
    for c in range(13): s.rect(gx+c*cw, gy+14+r*rh, cw, rh, CARD, "#EEEEEE", 0, 0.6)
def ghost(c0, c1, r0, r1, lab):
    x, y = gx+c0*cw, gy+14+r0*rh; w, h = (c1-c0+1)*cw, (r1-r0+1)*rh
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{FADE}" stroke-dasharray="3 2"/>')
    s.t(x+w/2, y+h/2+4, lab, 9.5, FADE, "middle")
ghost(1, 5, 0, 1, "B5:F9")
ghost(1, 1, 3, 4, "B20#")
ghost(5, 5, 3, 3, ""); ghost(7, 7, 3, 3, "")
ghost(1, 10, 6, 9, "B32:K56")
ghost(1, 10, 11, 13, "B63:K87"); ghost(12, 12, 11, 13, "M63#")
x, y = gx+3*cw, gy+14+3*rh
s.rect(x, y, cw, rh, ORANGE); s.t(x+cw/2, y+10, "5", 10, "#FFFFFF", "middle", "700")
s.t(x+cw/2, y+rh+12, "v_n_pts", 10, ORANGE, "middle", "700")
s.t(RX+20, 392, "Every spill is gone: only the input cell D20 is kept.", 12, GREY)
# ---------- right bottom: re-bind ----------
s.rect(RX, 414, RW, 188, CARD, LIGHT)
s.t(RX+20, 442, "C4  Force the chart to re-bind", 15, weight="700")
def mini(cx, cy, filled):
    for k in (.5, 1): s.add(f'<circle cx="{cx}" cy="{cy}" r="{34*k}" fill="none" stroke="{LIGHT}"/>')
    if filled:
        for i, (v, c) in enumerate(zip([.95, .1, .15, .85, .3], [GREEN, RED, RED, GREEN, RED])):
            pts = [(cx, cy)] + [(cx + max(v*34, 3)*math.sin(math.radians(i*72 + j*14.4)), cy - max(v*34, 3)*math.cos(math.radians(i*72 + j*14.4))) for j in range(5)]
            s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{c}" fill-opacity=".5"/>')
        s.add(f'<circle cx="{cx}" cy="{cy}" r="41" fill="none" stroke="{BLUE}" stroke-width="7"/>')
mini(RX+60, 508, False); s.t(RX+60, 570, "empty grid", 11, RED, "middle", "700")
s.add(f'<path d="M{RX+104} 508 H{RX+156}" stroke="{GREY}" stroke-width="1.6" marker-end="url(#ah)"/>')
s.t(RX+130, 498, "re-enter", 10.5, GREY, "middle")
mini(RX+206, 508, True); s.t(RX+206, 570, "renders", 11, GREEN, "middle", "700")
for j, t in enumerate(["Ctrl+Alt+F9 may not help.", "Re-enter each Values box,", "re-add the series, or", "cut and paste the chart."]):
    s.t(RX+264, 486+j*18, t, 11.5, GREY if j else NAVY, weight="400" if j else "700")
s.t(RX+20, 590, "A stale binding, not a limit: cell-less names do feed charts.", 12, GREY)
s.t(60, 650, "Only tblKPI and v_n_pts remain: every array lives in the Name Manager, with zero cells.", 18, weight="700")
s.save(sys.argv[1])
