import sys, os
out = sys.argv[1]
H = 50                      # same height for every key
B, BT, BB, R = 3, 3, 6, 6   # side, top, bottom bevel; corner radius
FS = 13                     # label font size
PAD = 9                     # label inset from key edge

def key(name, w, label=None, symbol=""):
    txt = ""
    if label:
        txt = (f'<text x="{PAD}" y="{BT+6+FS*0.75:.2f}" font-family="Arial, Helvetica, sans-serif" '
               f'font-weight="bold" font-size="{FS}" fill="#1f1f1f">{label}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" role="img" aria-label="{name} key">
  <defs>
    <linearGradient id="base" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#d6d6d6"/><stop offset="1" stop-color="#9c9c9c"/>
    </linearGradient>
    <linearGradient id="face" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f7f7f7"/><stop offset="1" stop-color="#d8d8d8"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="{H}" rx="{R}" fill="#8c8c8c"/>
  <rect x="1" y="1" width="{w-2}" height="{H-2}" rx="{R-1}" fill="url(#base)"/>
  <rect x="{B+0.5}" y="{BT}" width="{w-2*B-1}" height="{H-BT-BB}" rx="{R-2}" fill="url(#face)" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1"/>
  {txt}
  {symbol}
</svg>
'''
    with open(os.path.join(out, name + ".svg"), "w", newline="\n") as f:
        f.write(svg)

def arrow(direction):
    cx, cy = 16, 33
    rot = {"up": 0, "right": 90, "down": 180, "left": 270}[direction]
    return (f'<g transform="rotate({rot} {cx} {cy})" fill="#1f1f1f">'
            f'<rect x="{cx-1.25}" y="{cy-3}" width="2.5" height="10"/>'
            f'<path d="M{cx} {cy-8} L{cx+4} {cy-2} L{cx-4} {cy-2} Z"/></g>')

key("ctrl", 50, "Ctrl")
for d in ["up", "down", "left", "right"]:
    key(f"{d}-arrow", 50, None, arrow(d))

key("shift", 100, "Shift",
    '<path d="M13 40 L13 35 L9 35 L16.5 27.5 L24 35 L20 35 L20 40 Z" '
    'fill="none" stroke="#1f1f1f" stroke-width="1.4" stroke-linejoin="round"/>')
key("enter", 100, "Enter",
    '<path d="M86 24 L86 35 L71 35" fill="none" stroke="#1f1f1f" stroke-width="2" '
    'stroke-linejoin="round" stroke-linecap="round"/>'
    '<path d="M66 35 L73 30 L73 40 Z" fill="#1f1f1f"/>')
