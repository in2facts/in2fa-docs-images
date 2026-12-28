FONT = "Circe, 'Segoe UI', Arial, sans-serif"
MONO = "Consolas, 'Courier New', monospace"
NAVY, ORANGE, GREY, LIGHT, BG, BLUE, CARD = "#141421", "#F39454", "#70706F", "#D7D8D8", "#F6F6F6", "#C9DCE7", "#FFFFFF"

class Svg:
    def __init__(s, w, h, label):
        s.w, s.h, s.label, s.p = w, h, label, []
    def add(s, x): s.p.append(x)
    def t(s, x, y, txt, size=15, fill=NAVY, anchor="start", weight="400", font=None, style="normal"):
        f = f' font-family="{font}"' if font else ""
        st = ' font-style="italic"' if style == "italic" else ""
        s.add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{f}{st} xml:space="preserve">{txt}</text>')
    def rect(s, x, y, w, h, fill=CARD, stroke=None, rx=0, sw=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}/>')
    def header(s, left, right, title, title_w, sub):
        s.rect(0, 0, s.w, s.h, BG)
        s.t(60, 56, left, 14, weight="700")
        s.t(s.w-60, 56, right, 14, anchor="end")
        s.add(f'<text x="60" y="112" font-size="40" font-weight="300" fill="{NAVY}">{title}<tspan dx="9" dy="-9" font-size="52" font-weight="700" fill="{ORANGE}">_</tspan></text>')
        s.t(60, 140, sub, 16, GREY)
    def num(s, cx, cy, n, r=13):
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ORANGE}"/>')
        s.t(cx, cy+5, str(n), 14, anchor="middle", weight="700")
    def chip(s, x, y, txt, w=None, fill=BLUE):
        w = w or (len(txt)*8.2 + 20)
        s.rect(x, y, w, 28, fill, None, 4)
        s.t(x+10, y+19, txt, 14, font=MONO)
        return w
    def key(s, x, y, txt):
        w = len(txt)*8 + 16
        s.rect(x, y, w, 24, CARD, GREY, 4)
        s.rect(x+1, y+20, w-2, 3, LIGHT, None, 1)
        s.t(x+w/2, y+16, txt, 12, anchor="middle", weight="700")
        return w
    def arrow(s, x, y, size=1.0):
        s.add(f'<g transform="translate({x} {y}) scale({size})"><use href="#brand-arrow"/></g>')
    def returns(s, kind, y=150):
        """top-right badge: Returns: TABLE / SCALAR VALUE"""
        w = 96 + len(kind)*11.5
        x = 1140 - w
        s.rect(x, y, w, 34, ORANGE, None, 17)
        s.add(f'<text x="{x+w/2}" y="{y+23}" font-family="{FONT}" font-size="16" fill="#FFFFFF" text-anchor="middle"><tspan>Returns: </tspan><tspan font-weight="700">{kind}</tspan></text>')
    def save(s, path):
        defs = f'''<defs>
    <g id="brand-arrow">
      <path d="M1 15 L12 4 M4 4 H12 V12" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>
      <rect x="15" y="3" width="2.5" height="13" fill="{ORANGE}"/>
    </g>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{GREY}"/></marker>
  </defs>'''
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" '
               f'font-family="{FONT}" role="img" aria-label="{s.label}">\n  <title>{s.label}</title>\n  {defs}\n  '
               + "\n  ".join(s.p) + "\n</svg>\n")
        open(path, "w", encoding="utf-8", newline="\n").write(svg)

def tag_icon(s, x, y):
    s.add(f'<g transform="translate({x} {y})"><path d="M9 2 H30 V26 H9 L2 14 Z" fill="{CARD}" stroke="{NAVY}" stroke-width="1.8" stroke-linejoin="round"/>'
          f'<circle cx="9" cy="14" r="2" fill="none" stroke="{NAVY}" stroke-width="1.4"/>'
          f'<path d="M14 10 H26 M14 14 H26 M14 18 H22" stroke="{ORANGE}" stroke-width="2"/></g>')
def fx_icon(s, x, y):
    s.add(f'<g transform="translate({x} {y})"><rect x="0" y="0" width="30" height="28" rx="4" fill="{CARD}" stroke="{NAVY}" stroke-width="1.8"/>'
          f'<text x="15" y="20" font-family="Cambria, \'Times New Roman\', serif" font-style="italic" font-size="17" fill="{NAVY}" text-anchor="middle">fx</text></g>')
def action_icon(s, x, y):
    s.add(f'<g transform="translate({x} {y})"><rect x="0" y="0" width="30" height="28" rx="4" fill="{CARD}" stroke="{NAVY}" stroke-width="1.8"/>'
          f'<g transform="translate(6 5)"><use href="#brand-arrow"/></g></g>')
