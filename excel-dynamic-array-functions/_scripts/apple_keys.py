import sys, os
out = sys.argv[1]
H = 50
FONT = "-apple-system, 'SF Pro Text', 'Helvetica Neue', Helvetica, Arial, sans-serif"
INK = "#1d1d1f"
LINE = f'fill="none" stroke="{INK}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"'

def key(name, w, label, body):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" role="img" aria-label="{label} key">
  <defs>
    <linearGradient id="cap" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#f3f3f5"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="{H}" rx="7" fill="#c9c9ce"/>
  <rect x="0.75" y="0.5" width="{w-1.5}" height="48" rx="6.5" fill="url(#cap)"/>
{body}
</svg>
'''
    with open(os.path.join(out, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)

def text(x, s, anchor="start"):
    return f'  <text x="{x}" y="41" text-anchor="{anchor}" font-family="{FONT}" font-size="11" fill="{INK}">{s}</text>'

# return: arrow top-right, word bottom-right (right-hand key)
key("enter", 100, "return",
    f'  <path d="M90 9 L90 18 L78 18" {LINE}/>\n  <path d="M81 15 L78 18 L81 21" {LINE}/>\n' + text(91, "return", "end"))

# shift: outlined arrow top-left, word bottom-left (left-hand key)
key("shift", 100, "shift",
    f'  <path d="M12.5 21 L12.5 16 L9 16 L15 9.5 L21 16 L17.5 16 L17.5 21 Z" {LINE}/>\n' + text(9, "shift"))

# control: caret top-right, word bottom-left
key("ctrl", 60, "control",
    f'  <path d="M46 15 L50 10.5 L54 15" {LINE}/>\n' + text(9, "control"))

# arrows: small filled triangle, centred
def tri(direction):
    cx, cy = 25, 25
    rot = {"up": 0, "right": 90, "down": 180, "left": 270}[direction]
    return (f'  <path d="M{cx} {cy-4} L{cx+4.5} {cy+3.5} L{cx-4.5} {cy+3.5} Z" fill="{INK}" '
            f'transform="rotate({rot} {cx} {cy})"/>')
for d in ["up", "down", "left", "right"]:
    key(f"{d}-arrow", 50, f"{d} arrow", tri(d))
