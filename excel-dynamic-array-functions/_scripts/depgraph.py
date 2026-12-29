import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"; HL = "#FDE9DC"
s = Svg(1200, 680, "The Stage C dependency graph: tblKPI and v_n_pts are the only inputs; every other node is a formula-only defined name with zero cells, feeding the radar chart")
s.header("Labs", "Excel dynamic array functions", "The in-memory dependency graph", 0,
         "Every arrow is a formula reference. Only the two green inputs live in cells; every other name has zero cells.")
W, H = 136, 46
X = [60 + i*160 for i in range(7)]
N = {}
def node(key, col, y, title, sub, kind="name", h=H):
    x = X[col]
    fill, stroke = {"input": ("#E3F1E8", GREEN), "name": (CARD, SPILL), "chart": ("#E1ECF6", SPILL)}[kind]
    N[key] = (x, y, h)
    DRAW.append((x, y, h, fill, stroke, kind, title, sub))
DRAW = []
def draw_nodes():
    for x, y, h, fill, stroke, kind, title, sub in DRAW:
        s.rect(x, y, W, h, fill, stroke, 6, 2 if kind != "name" else 1.4)
        ty = y+20 if kind != "chart" else y+30
        s.t(x+W/2, ty, title, 12 if kind != "chart" else 14, NAVY, "middle", "700", font=MONO if kind != "chart" else None)
        s.t(x+W/2, ty+16, sub, 11, GREY, "middle")
EDGES = []
def edge(a, b, col=GREY, dy1=0, dy2=0):
    xa, ya, ha = N[a]; xb, yb, hb = N[b]
    x1, y1 = xa+W, ya+ha/2; x2, y2 = xb-6, yb+hb/2
    m = (x2-x1)*0.5
    EDGES.append(f'<path d="M{x1} {y1} C {x1+m} {y1}, {x2-m} {y2}, {x2} {y2}" fill="none" stroke="{col}" stroke-width="1.4" marker-end="url(#ah)"/>')
def lane(a, b, yl, col, dy1=0, dy2=0):
    xa, ya, ha = N[a]; xb, yb, hb = N[b]
    x1, y1 = xa+W, ya+ha/2; x2, y2 = xb-6, yb+hb/2
    EDGES.append(f'<path d="M{x1} {y1} C {x1+30} {y1}, {x1+10} {yl}, {x1+40} {yl} H{x2-60} C {x2-20} {yl}, {x2-40} {y2}, {x2} {y2}" fill="none" stroke="{col}" stroke-width="1.4" marker-end="url(#ah)"/>')
node("tbl", 0, 250, "tblKPI", "source table", "input")
node("npts", 0, 470, "v_n_pts", "input cell D20", "input")
node("sum", 1, 250, "t_summary", "HSTACK, 5 × 5")
node("kpis", 2, 196, "t_kpis", "KPI names")
node("lbl", 2, 266, "t_donut_labels", "∆pp labels")
node("meas", 2, 380, "v_n_meas", "= 5 KPIs")
node("donut", 3, 196, "t_srs_donut", "five 1s")
node("tot", 3, 300, "v_tot_pts", "= 25 points")
node("avg", 4, 400, "t_srs_avg", "25 × 5 matrix")
node("sel", 4, 470, "t_srs_sel", "25 × 5 matrix")
node("avgN", 5, 400, "t_avg_*", "VA … OH, 5 series")
node("selN", 5, 470, "t_sel_*", "VA … OH, 5 series")
node("chart", 6, 250, "Radar chart", "11 series", "chart", h=210)
edge("tbl", "sum")
edge("sum", "kpis", dy1=-8); edge("sum", "lbl"); edge("sum", "meas", dy1=8)
edge("kpis", "donut")
xa, ya, ha = N["npts"]; xb, yb, hb = N["tot"]
EDGES.append(f'<path d="M{xa+W} {ya+ha/2} C {xa+W+40} {ya+ha/2}, {xa+W+20} 452, {xa+W+60} 452 H{xb+W/2-20} Q {xb+W/2} 452, {xb+W/2} 432 V{yb+hb+6}" fill="none" stroke="{GREEN}" stroke-width="1.4" marker-end="url(#ah)"/>')
edge("meas", "tot", dy2=-8)
for t, d in (("avg", -8), ("sel", 8)):
    edge("tot", t, dy1=(-6 if t == "avg" else 6), dy2=d)
    edge("meas", t, dy1=(-4 if t == "avg" else 4), dy2=0)
    lane("npts", t, 528 if t == "avg" else 522, GREEN, dy1=(8 if t == "avg" else 4), dy2=(-14 if t == "avg" else 14))
    lane("tbl", t, 364 if t == "avg" else 370, GREEN, dy1=(10 if t == "avg" else 14), dy2=(-16 if t == "avg" else 16))
edge("avg", "avgN", SPILL); edge("sel", "selN", SPILL)
edge("avgN", "chart", SPILL, dy2=40); edge("selN", "chart", SPILL, dy2=70)
edge("donut", "chart", SPILL, dy2=-60)
edge("kpis", "chart", SPILL, dy2=-80)
edge("lbl", "chart", SPILL, dy2=-30)
for e in EDGES: s.add(e)
draw_nodes()
# redraw nodes on top of edges: re-add node shapes by moving them to the end
# (simple approach: draw nodes again)
for key, (x, y, h) in list(N.items()): pass
# mini radar in chart node
cx, cy = X[6]+W/2, 250+130
for k in (.5, 1): s.add(f'<circle cx="{cx}" cy="{cy}" r="{30*k}" fill="none" stroke="{LIGHT}"/>')
for i, (v, c) in enumerate(zip([.95, .1, .15, .85, .3], [GREEN, RED, RED, GREEN, RED])):
    pts = [(cx, cy)] + [(cx + max(v*30, 3)*math.sin(math.radians(i*72 + j*14.4)), cy - max(v*30, 3)*math.cos(math.radians(i*72 + j*14.4))) for j in range(5)]
    s.add('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{c}" fill-opacity=".5"/>')
s.add(f'<circle cx="{cx}" cy="{cy}" r="37" fill="none" stroke="{BLUE}" stroke-width="6"/>')
# legend + band
s.rect(60, 548, 1080, 56, HL, None, 4)
s.rect(80, 566, 18, 18, "#E3F1E8", GREEN, 4, 2); s.t(106, 580, "input, lives in a cell", 12, GREY)
s.rect(270, 566, 18, 18, CARD, SPILL, 4, 1.4); s.t(296, 580, "defined name, zero cells", 12, GREY)
s.t(480, 580, "Change tblKPI or v_n_pts: the whole graph recomputes in memory and the chart redraws.", 13, NAVY, weight="700")
s.t(60, 650, "The workbook's only editable surface is its inputs: no intermediate cell is ever touched.", 18, weight="700")
s.save(sys.argv[1])
