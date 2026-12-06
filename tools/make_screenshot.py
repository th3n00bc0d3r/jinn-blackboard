#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render docs/screenshot.png: a demo board drawn with the app's own chalk engine.
Needs a display (or xvfb-run). Uses a throwaway data directory."""
import importlib.machinery, importlib.util, math, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["XDG_DATA_HOME"] = tempfile.mkdtemp()
loader = importlib.machinery.SourceFileLoader("jinn_blackboard", os.path.join(HERE, "..", "jinn-blackboard"))
spec = importlib.util.spec_from_loader("jinn_blackboard", loader)
jb = importlib.util.module_from_spec(spec); loader.exec_module(jb)
import cairo

b = jb.Board()
b.z, b.ox, b.oy = 1.0, 0.0, 0.0
b.tz, b.tox, b.toy = b.z, b.ox, b.oy
n = [0]


def stroke(pts, color=0, size=1, wobble=0.6):
    """Draw a polyline (screen coords) as one chalk stroke."""
    b.color, b.size, b.tool = color, size, "chalk"
    k = ("m", 1)
    n[0] += 1
    b.s_begin(k, *pts[0])
    for i, (x, y) in enumerate(pts[1:]):
        b.s_move(k, x + wobble * math.sin(i * 1.7 + n[0]), y + wobble * math.cos(i * 1.3 + n[0]))
    b.s_end(k)


def text(s, x, y, size, color=0, chalk=1, font="Serif", slant=cairo.FONT_SLANT_ITALIC):
    """Chalk-write text by turning its outline into strokes."""
    surf = cairo.ImageSurface(cairo.FORMAT_A8, 10, 10)
    cr = cairo.Context(surf)
    cr.select_font_face(font, slant, cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)
    cr.move_to(x, y); cr.text_path(s)
    cr.set_tolerance(0.4)
    pts = []
    for kind, p in cr.copy_path_flat():
        if kind == cairo.PATH_MOVE_TO:
            if len(pts) > 1:
                stroke(pts, color, chalk, 0.3)
            pts = [p]
        elif kind == cairo.PATH_LINE_TO:
            pts.append(p)
        elif kind == cairo.PATH_CLOSE_PATH and pts:
            pts.append(pts[0])
    if len(pts) > 1:
        stroke(pts, color, chalk, 0.3)


def circle(cx, cy, r, color, size=1, start=0.0, end=2 * math.pi):
    stroke([(cx + r * math.cos(a), cy + r * math.sin(a))
            for a in [start + (end - start) * i / 90 for i in range(91)]], color, size)


W, H = b.W, b.H
sx = W / 1805.0
text("Jinn Blackboard", 150 * sx, 210 * sx, 120 * sx, color=0, chalk=1)
text("an infinite chalkboard for touch screens", 160 * sx, 300 * sx, 44 * sx, color=1, chalk=0)
# sun + rays
circle(1450 * sx, 230 * sx, 70 * sx, 1, 2)
for i in range(12):
    a = i * math.pi / 6
    stroke([(1450 * sx + 95 * sx * math.cos(a), 230 * sx + 95 * sx * math.sin(a)),
            (1450 * sx + 135 * sx * math.cos(a), 230 * sx + 135 * sx * math.sin(a))], 1, 1)
# little house
hx, hy = 260 * sx, 560 * sx
stroke([(hx, hy + 220 * sx), (hx, hy + 80 * sx), (hx + 130 * sx, hy - 20 * sx), (hx + 260 * sx, hy + 80 * sx),
        (hx + 260 * sx, hy + 220 * sx), (hx, hy + 220 * sx)], 3, 1)
stroke([(hx + 100 * sx, hy + 220 * sx), (hx + 100 * sx, hy + 140 * sx), (hx + 160 * sx, hy + 140 * sx),
        (hx + 160 * sx, hy + 220 * sx)], 3, 1)
# formula + arrow
text("E = mc²", 760 * sx, 700 * sx, 110 * sx, color=4, chalk=1, font="Sans", slant=cairo.FONT_SLANT_NORMAL)
stroke([(640 * sx, 650 * sx), (730 * sx, 660 * sx)], 2, 1)
stroke([(705 * sx, 640 * sx), (730 * sx, 660 * sx), (702 * sx, 678 * sx)], 2, 1)
# wavy underline + a star
stroke([(160 * sx + i * 12 * sx, 330 * sx + 8 * sx * math.sin(i / 2.2)) for i in range(80)], 2, 0)
cx, cy, R = 1380 * sx, 640 * sx, 90 * sx
star = [(cx + (R if i % 2 == 0 else R * 0.42) * math.sin(i * math.pi / 5),
         cy - (R if i % 2 == 0 else R * 0.42) * math.cos(i * math.pi / 5)) for i in range(11)]
stroke(star, 5, 1)
# a smudge from the sponge
b.s_begin(("m", 3), 1150 * sx, 860 * sx, erase=True); b.s_move(("m", 3), 1330 * sx, 880 * sx); b.s_end(("m", 3))

out = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
cr = cairo.Context(out)
b.toast = None
b.render_view(cr); b.draw_frame(cr); b.draw_toolbar(cr)
path = os.path.join(HERE, "..", "docs", "screenshot.png")
out.write_to_png(path)
print("wrote", os.path.normpath(path))
