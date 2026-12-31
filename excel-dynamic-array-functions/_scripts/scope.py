import sys, math; sys.path.insert(0, sys.argv[2])
from house import *
SPILL = "#4A86C5"; HL = "#FDE9DC"; FADE = "#A9AAAA"; GREEN = "#217346"; RED = "#C0392B"
PINK, PINKD = "#F1C6E3", "#C77DB0"
s = Svg(1200, 680, "Range names: private names have worksheet scope, are fully qualified like Sheet1!RangeName and can repeat on every sheet; public names have workbook scope, are unqualified and exist once")
s.header("Fundamentals", "Excel dynamic array functions", "Private versus public range names", 0,
         "The Scope of a name decides who can read it: one worksheet, or the whole workbook.")
def tag(x, y, txt, w=190):
    s.add(f'<path d="M{x-34} {y+30} C{x-24} {y+22} {x-14} {y+22} {x+8} {y+16}" fill="none" stroke="#8A7A5C" stroke-width="1.6"/>')
    s.add(f'<path d="M{x} {y+16} L{x+16} {y} H{x+w} V{y+32} H{x+16} Z" fill="{CARD}" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>')
    s.add(f'<circle cx="{x+14}" cy="{y+16}" r="3.5" fill="#F6F6F6" stroke="#8A7A5C" stroke-width="1.4"/>')
    s.t(x+28, y+21, txt, 14, SPILL, weight="700", font=MONO)
def diary(x, y):
    s.rect(x+6, y+4, 70, 88, PINKD, None, 6)
    s.rect(x, y, 70, 88, PINK, PINKD, 6, 1.6)
    s.rect(x, y, 12, 88, PINKD, None, 3)
    s.rect(x+46, y+84, 8, 16, "#B0306E", None, 1)
    s.rect(x+62, y+34, 16, 20, "#D9A441", "#8A6A1E", 3, 1.2)
    s.add(f'<circle cx="{x+70}" cy="{y+44}" r="2.5" fill="#8A6A1E"/>')
def register(x, y):
    s.add(f'<path d="M{x} {y+8} Q{x+40} {y} {x+80} {y+10} V{y+90} Q{x+40} {y+80} {x} {y+88} Z" fill="#FBF3E4" stroke="#8A6A1E" stroke-width="1.6"/>')
    s.add(f'<path d="M{x+160} {y+8} Q{x+120} {y} {x+80} {y+10} V{y+90} Q{x+120} {y+80} {x+160} {y+88} Z" fill="#FBF3E4" stroke="#8A6A1E" stroke-width="1.6"/>')
    for k in range(5):
        s.rect(x+14, y+24+k*11, 52, 2.2, GREY); s.rect(x+94, y+24+k*11, 52 if k != 4 else 30, 2.2, GREY)
    s.rect(x+122, y+4, 10, 40, RED, None, 1)
def warn(x, y):
    s.add(f'<path d="M{x+20} {y} L{x+40} {y+34} H{x} Z" fill="#F7D046" stroke="{RED}" stroke-width="2.4" stroke-linejoin="round"/>')
    s.t(x+20, y+30, "!", 20, RED, "middle", "700")
def infinity(cx, cy, a=46):
    pts = []
    for k in range(101):
        th = 2*math.pi*k/100
        d = 1 + math.sin(th)**2
        pts.append(f"{cx + a*math.cos(th)/d:.1f},{cy + a*math.sin(th)*math.cos(th)/d:.1f}")
    s.add(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GREY}" stroke-width="9" stroke-linejoin="round"/>')
Y, H, W = 172, 422, 530
for x0, title, sub, col in [(60, "Private", "worksheet scope", PINKD), (610, "Public", "workbook scope", "#8A6A1E")]:
    s.rect(x0, Y, W, H, CARD, LIGHT)
    s.rect(x0, Y, W, 5, col)
    s.t(x0+24, Y+40, title, 22, weight="700")
    s.t(x0+24+len(title)*12+14, Y+40, sub, 15, GREY)
# ---------- private ----------
L = 60
diary(L+34, Y+64)
s.t(L+150, Y+92, "Like a diary", 16, weight="700")
s.t(L+150, Y+114, "only the sheet that owns the name", 13, GREY)
s.t(L+150, Y+132, "can read it", 13, GREY)
s.t(L+24, Y+196, "Fully qualified", 15, GREEN, weight="700")
s.t(L+150, Y+196, "the sheet name is part of the name", 12, GREY)
for i in range(3):
    tag(L+80+i*26, Y+214+i*40, f"=Sheet{i+1}!RangeName", 222)
infinity(L+96, Y+370)
s.t(L+170, Y+366, "similar names", 18, GREEN, weight="700")
s.t(L+170, Y+388, "the same text can exist once on every sheet", 12, GREY)
# ---------- public ----------
R = 610
register(R+24, Y+60)
s.t(R+210, Y+92, "Like a condolence register", 16, weight="700")
s.t(R+210, Y+114, "open on the table for everyone:", 13, GREY)
s.t(R+210, Y+132, "every sheet can read it", 13, GREY)
s.t(R+24, Y+196, "Unqualified", 15, GREEN, weight="700")
s.t(R+150, Y+196, "just the name, no sheet in front", 12, GREY)
tag(R+80, Y+214, "=RangeName", 160)
warn(R+80, Y+270)
s.t(R+134, Y+284, "A private name with the same text", 13, NAVY, weight="700")
s.t(R+134, Y+302, "takes priority on its own sheet,", 13, GREY)
s.t(R+134, Y+320, "the public one is then shadowed", 13, GREY)
s.t(R+96, Y+400, "1", 84, GREY, "middle", "300")
s.t(R+170, Y+366, "unique name", 18, GREEN, weight="700")
s.t(R+170, Y+388, "the text exists once in the whole workbook", 12, GREY)
s.t(60, 650, "Private names may repeat on every sheet; a public name is unique in the workbook.", 18, weight="700")
s.save(sys.argv[1])
