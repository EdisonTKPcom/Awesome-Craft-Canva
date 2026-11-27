#!/usr/bin/env python3
"""Dusk workshop pixel banner for Awesome Craft Canva. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "K": ["101", "101", "110", "101", "101"],
    "N": ["101", "111", "111", "101", "101"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "V": ["101", "101", "101", "101", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#f4ece4"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Warm dusk over a paper-and-ink workshop, no brand marks
sky = ["#1a1414", "#201818", "#2a1c18", "#322018", "#3a281c", "#443024", "#4c3828"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4, c)
r(0, 22, W, 2, "#c4846a")
r(0, 24, W, 2, "#5a3a32")
r(0, 26, W, 8, "#161214")
r(0, 26, W, 1, "#4a3a34")

title = "CRAFT CANVA"
tx, ty = 28, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#f4ece4")

# Distant workshop silhouettes
for i, x in enumerate(range(6, 96, 6)):
    h = 3 + (i * 2) % 5
    r(x, 22 - h, 4, h, "#18141a")
    if i % 2 == 0:
        r(x + 1, 22 - h + 1, 1, 1, "#e08a6a", "led")
    if i % 3 == 0:
        r(x + 2, 22 - 2, 1, 1, "#f0d0a0", "led2")

# Workbench
r(2, 26, 96, 2, "#4a3a32")
r(2, 28, 96, 5, "#161214")
r(2, 28, 96, 1, "#6a5848")

# Left: a design canvas on a stand (generic artboard, no logos)
r(8, 18, 2, 8, "#3a3028")  # easel leg
r(18, 18, 2, 8, "#3a3028")
r(6, 13, 16, 12, "#1a1614")
r(6, 13, 16, 1, "#e08a6a")
r(8, 16, 12, 7, "#f0e6d8")
r(9, 17, 4, 3, "#c45a4a", "glow")
r(14, 17, 5, 2, "#3d8a8a", "glow2")
r(9, 21, 8, 1, "#2a3a44", "led")

# Centre: a colour palette
r(28, 13, 40, 13, "#1a1614")
r(28, 13, 40, 1, "#f0d0a0")
# palette wells
wells = [
    (31, 17, "#c45a4a"),
    (36, 17, "#e08a6a"),
    (41, 17, "#f0d0a0"),
    (46, 17, "#7ec8a0"),
    (51, 17, "#3d8a8a"),
    (56, 17, "#5a6ab0"),
    (61, 17, "#c4c8d0"),
    (31, 21, "#8a3a4a", "glow"),
    (36, 21, "#e0b070", "glow2"),
    (41, 21, "#2a4a58", "led"),
    (46, 21, "#7ec8c4", "led2"),
    (51, 21, "#c4844a", "sweep"),
    (56, 21, "#3dbea0", "led3"),
    (61, 21, "#e8f0ee", "glow3"),
]
for item in wells:
    x, y, c = item[0], item[1], item[2]
    cls = item[3] if len(item) > 3 else None
    r(x, y, 3, 2, c, cls)

# Right: typography / type-case blocks
r(72, 13, 22, 13, "#1a1614")
r(72, 13, 22, 1, "#e08a6a")
r(74, 16, 18, 8, "#0e0c10")
r(76, 17, 6, 2, "#f0d0a0", "glow")
r(84, 17, 6, 2, "#c4c8d0", "glow2")
r(76, 20, 10, 1, "#e08a6a", "led")
r(76, 22, 14, 1, "#7ec8c4", "sweep")

# Ceiling ticks
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#e08a6a", "#f0d0a0", "#7ec8c4", "#c4844a"][i % 4]
    r(x, 8, 1, 1, col, cls)

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#e8d8cc">'
    f"&gt; open tools, the design service is not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-canva.svg"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(svg)
print(f"wrote {dest}")
