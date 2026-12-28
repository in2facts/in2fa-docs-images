import sys
F = "'Segoe UI', Calibri, Arial, sans-serif"
M = "Consolas, 'Cascadia Mono', 'Courier New', monospace"
G = "#217346"      # Excel green: relative-reference side
B = "#2f5f9e"      # blue: LAMBDA side
INK, MUTE, LINE = "#1f1f1f", "#5f5f5f", "#d0d0d0"
W, H = 900, 540
p = []
def t(x, y, s, size=13, fill=INK, anchor="start", weight="normal", font=F, style="normal"):
    p.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" xml:space="preserve">{s}</text>')
def box(x, y, w, h, fill="#ffffff", stroke=LINE, rx=4, sw=1):
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

p.append('''<defs>
    <marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#217346"/></marker>
    <marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#2f5f9e"/></marker>
  </defs>''')
p.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

for x0, col, title, sub in [(20, G, "Relative references", "udf_YTD — the legacy way"),
                            (460, B, "LAMBDA", "udf_YTD_Lambda — the modern way")]:
    box(x0, 16, 420, 470, "#ffffff", LINE, 8)
    p.append(f'<rect x="{x0}" y="16" width="420" height="6" rx="3" fill="{col}"/>')
    t(x0+20, 50, title, 18, col, weight="bold")
    t(x0+20, 70, sub, 13, MUTE)
    t(x0+20, 98, "NAME MANAGER · REFERS TO", 10.5, MUTE, weight="bold")
    t(x0+20, 172, "TYPED IN THE CELL", 10.5, MUTE, weight="bold")

# --- left: definition and call
box(40, 106, 380, 40, "#f5f5f5")
t(52, 131, "= IF( MTD!C$2, MTD!C10, MTD!C10 + YTD!B10 )", 12.5, INK, font=M)
box(40, 180, 380, 32, "#f5f5f5")
t(52, 201, "= udf_YTD", 12.5, INK, font=M)
t(408, 201, "no arguments", 11, G, "end", style="italic")

# --- left: mini sheets
def sheet(x, name, labels):
    t(x, 246, name, 11, MUTE, weight="bold")
    cw, rhw = 52, 24
    for i, c in enumerate("BCD"):
        box(x+rhw+i*cw, 252, cw, 20, "#f0f0f0", LINE, 0)
        t(x+rhw+i*cw+cw/2, 266, c, 11, MUTE, "middle")
    for (y, r) in [(272, "2"), (316, "10")]:
        box(x, y, rhw, 28, "#f0f0f0", LINE, 0); t(x+rhw/2, y+18, r, 11, MUTE, "middle")
        for i in range(3):
            box(x+rhw+i*cw, y, cw, 28, "#ffffff", LINE, 0)
    t(x+rhw+cw*1.5, 311, "⋮", 12, MUTE, "middle")
    for (ci, y), (txt, fill, stroke) in labels.items():
        bx = x+rhw+ci*cw
        box(bx, y, cw, 28, fill, stroke, 0, 2 if stroke != LINE else 1)
        t(bx+cw/2, y+18, txt, 10.5, INK, "middle")
    return lambda ci, y: (x+rhw+ci*cw+cw/2, y+14)
mtd = sheet(44, "MTD", {(1, 272): ("flag", "#fff6d5", LINE), (1, 316): ("actual", "#e9f3ec", LINE)})
ytd = sheet(244, "YTD", {(0, 316): ("prior", "#e9f3ec", LINE), (1, 316): ("result", "#ffffff", G)})
cx, cy = ytd(1, 316)
for (tx, ty), path in [(ytd(0, 316), None), (mtd(1, 316), None), (mtd(1, 272), None)]:
    pass
# arrows from calling cell (YTD!C10) to its three inputs
px, py = ytd(0, 316); ax, ay = mtd(1, 316); fx, fy = mtd(1, 272)
p.append(f'<path d="M{cx-16} {cy+14} Q {(cx-16+px)/2} {cy+34} {px+4} {py+16}" fill="none" stroke="{G}" stroke-width="1.6" marker-end="url(#ag)"/>')
p.append(f'<path d="M{cx+8} {cy+14} C {cx+8} {cy+80}, {ax} {cy+80}, {ax} {ay+16}" fill="none" stroke="{G}" stroke-width="1.6" marker-end="url(#ag)"/>')
p.append(f'<path d="M{cx} {cy-14} C {cx} {fy-50}, {fx+90} {fy}, {fx+28} {fy}" fill="none" stroke="{G}" stroke-width="1.6" marker-end="url(#ag)"/>')
t(230, 412, "Inputs found from the position of the cell the name is typed in:", 11.5, INK, "middle")
t(230, 429, "the same offsets, reapplied wherever = udf_YTD is used.", 11.5, INK, "middle")

# --- right: definition and call
box(480, 106, 380, 56, "#f5f5f5")
t(492, 129, "= LAMBDA( is_jan, mtd_actual, prior_ytd,", 12, INK, font=M)
t(492, 149, "    IF( is_jan, mtd_actual, mtd_actual + prior_ytd ) )", 12, INK, font=M)
box(480, 180, 380, 32, "#f5f5f5")
t(492, 201, "= udf_YTD_Lambda( MTD!O$2, MTD!O10, YTD!N10 )", 12, INK, font=M)

# --- right: arguments -> parameters -> function
args = [("MTD!O$2", "is_jan", "#fff6d5"), ("MTD!O10", "mtd_actual", "#eaf0f8"), ("YTD!N10", "prior_ytd", "#eaf0f8")]
t(484, 246, "ARGUMENTS", 10.5, MUTE, weight="bold"); t(628, 246, "PARAMETERS", 10.5, MUTE, weight="bold")
for i, (a, prm, fill) in enumerate(args):
    y = 258 + i*42
    box(484, y, 96, 28, fill, LINE); t(532, y+18, a, 11.5, INK, "middle", font=M)
    p.append(f'<line x1="582" y1="{y+14}" x2="624" y2="{y+14}" stroke="{B}" stroke-width="1.6" marker-end="url(#ab)"/>')
    box(628, y, 100, 28, "#ffffff", B); t(678, y+18, prm, 11.5, B, "middle", font=M)
    p.append(f'<path d="M730 {y+14} C 748 {y+14}, 748 300, 764 300" fill="none" stroke="{B}" stroke-width="1.6"/>')
box(764, 280, 80, 40, B, B, 6)
t(804, 305, "IF( … )", 12, "#ffffff", "middle", font=M)
p.append(f'<line x1="804" y1="322" x2="804" y2="352" stroke="{B}" stroke-width="1.6" marker-end="url(#ab)"/>')
t(804, 370, "result", 11.5, B, "middle")
t(670, 412, "Inputs passed in explicitly as parameters:", 11.5, INK, "middle")
t(670, 429, "every call site types all three references by hand.", 11.5, INK, "middle")

# --- pros and cons
def pc(x, y, ok, s):
    mark, col = ("✓", "#217346") if ok else ("✗", "#c0392b")
    t(x, y, mark, 14, col, weight="bold"); t(x+20, y, s, 12, INK)
pc(40, 458, True, "No arguments: can't be pointed at the wrong cell")
pc(40, 476, False, "Hidden: depends on the cell active at definition")
pc(480, 458, True, "Explicit, self-documenting signature")
pc(480, 476, False, "One mistyped argument breaks it silently")

t(W/2, 516, "Same result. The difference is how the input arrives: by position (implicit) or by parameter (explicit).", 13, INK, "middle", weight="bold")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
       f'aria-label="udf_YTD with relative references compared with udf_YTD_Lambda">\n  ' + "\n  ".join(p) + "\n</svg>\n")
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(svg)
