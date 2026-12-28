import re, sys, pathlib
BASE = "https://in2facts.blob.core.windows.net/training/excel-dynamic-array-functions/"
def img(name, alt):
    return f'<img src="{BASE}{name}.svg" alt="{alt}" style="height:22px; vertical-align:middle"/>'
CSE = " ".join([img("ctrl", "Ctrl"), img("shift", "Shift"), img("enter", "Enter")])
ENT = img("enter", "Enter")
pat_cse = re.compile(r'(\*\*)?`Ctrl \+ Shift \+ Enter`(\*\*)?')
pat_ent = re.compile(r'(\*\*)?`Enter`(\*\*)?')
for p in pathlib.Path(sys.argv[1]).rglob("*.md"):
    s = p.read_text(encoding="utf-8")
    if BASE + "enter.svg" in s:
        continue  # already done
    out, fence, n = [], False, 0
    for line in s.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and not line.lstrip().startswith("#"):
            line, a = pat_cse.subn(lambda m: m.group(0) + " " + CSE, line)
            line, b = pat_ent.subn(lambda m: m.group(0) + " " + ENT, line)
            n += a + b
        out.append(line)
    if n:
        p.write_text("\n".join(out), encoding="utf-8", newline="")
        print(n, p)
