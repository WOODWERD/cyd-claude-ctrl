#!/usr/bin/env python3
"""Claude Ctrl's icons, drawn as 28 px alpha masks and written as LVGL 9 A8 C files.

Return and Command are Flow Ctrl v1.1.0's own (same geometry), so the two buttons read alike.
The rest are new for Claude Ctrl: a microphone for Talk (Claude's dictation button), a rounded
square for Stop (Claude's stop button), a chat bubble for App and a prompt for Terminal.
Icons are alpha only; the firmware recolours them per state.

Needs Pillow. Usage, from the repo root:  python3 tools/make_icons.py
"""
import os
from PIL import Image, ImageDraw

S, K = 28, 8
N = S * K
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "icons")
SRC = os.path.join(HERE, "..", "src", "assets")
os.makedirs(OUT, exist_ok=True)


def canvas():
    im = Image.new("L", (N, N), 0)
    return im, ImageDraw.Draw(im)


def P(x, y):
    return (x * K, y * K)


def dot(d, x, y, w):
    cx, cy = P(x, y); r = w / 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)


def stroke(d, pts, w):
    for a, b in zip(pts, pts[1:]):
        d.line((*P(*a), *P(*b)), fill=255, width=w)
    for p in pts:
        dot(d, *p, w)


def write(im, name):
    im = im.resize((S, S), Image.LANCZOS)
    rgba = Image.new("RGBA", (S, S), (255, 255, 255, 0)); rgba.putalpha(im)
    rgba.save(os.path.join(OUT, f"{name}.png"))
    px = list(im.tobytes())
    rows = ",\n".join("    " + ",".join(f"0x{v:02x}" for v in px[y * S:(y + 1) * S]) for y in range(S))
    open(os.path.join(SRC, f"{name}.c"), "w").write(f"""#if defined(LV_LVGL_H_INCLUDE_SIMPLE)
#include "lvgl.h"
#else
#include "lvgl/lvgl.h"
#endif

#ifndef LV_ATTRIBUTE_MEM_ALIGN
#define LV_ATTRIBUTE_MEM_ALIGN
#endif

static const LV_ATTRIBUTE_MEM_ALIGN LV_ATTRIBUTE_LARGE_CONST uint8_t {name}_map[] = {{
{rows},
}};

const lv_image_dsc_t {name} = {{
  .header = {{
    .magic = LV_IMAGE_HEADER_MAGIC,
    .cf = LV_COLOR_FORMAT_A8,
    .flags = 0,
    .w = {S},
    .h = {S},
    .stride = {S},
    .reserved_2 = 0,
  }},
  .data_size = sizeof({name}_map),
  .data = {name}_map,
  .reserved = NULL,
}};
""")


# Return: down from the top right, then left to an arrowhead (Flow Ctrl v1.1.0)
im, d = canvas()
w = int(2.8 * K)
d.line((*P(21.0, 4.5), *P(21.0, 17.0)), fill=255, width=w)
d.line((*P(22.4, 17.0), *P(9.5, 17.0)), fill=255, width=w)
dot(d, 21.0, 4.5, w); dot(d, 21.0, 17.0, w)
d.polygon([P(4.0, 17.0), P(11.5, 10.5), P(11.5, 23.5)], fill=255)
write(im, "ic_return")

# Command: a square with a loop on each corner (Flow Ctrl v1.1.0)
im, d = canvas()
a, b, r, w = 10.5, 17.5, 4.0, int(2.3 * K)
for y in (a, b): d.line((*P(a - r, y), *P(b + r, y)), fill=255, width=w)
for x in (a, b): d.line((*P(x, a - r), *P(x, b + r)), fill=255, width=w)
for cx, cy, start in ((a - r, a - r, 90), (b + r, a - r, 180), (b + r, b + r, 270), (a - r, b + r, 0)):
    x0, y0 = P(cx - r, cy - r); x1, y1 = P(cx + r, cy + r)
    d.arc((x0 - w / 2, y0 - w / 2, x1 + w / 2, y1 + w / 2), start, start + 270, fill=255, width=w)
write(im, "ic_cmd")

# Microphone: a solid capsule, a cradle under it, a stem and a foot
im, d = canvas()
w = int(2.4 * K)
d.rounded_rectangle((*P(9.5, 2.0), *P(18.5, 17.0)), radius=int(4.5 * K), fill=255)
x0, y0 = P(5.5, 6.5); x1, y1 = P(22.5, 20.5)
d.arc((x0, y0, x1, y1), 0, 180, fill=255, width=w)
dot(d, 5.5 + w / K / 2, 13.5, w); dot(d, 22.5 - w / K / 2, 13.5, w)
stroke(d, [(14.0, 20.5), (14.0, 25.0)], w)
stroke(d, [(9.5, 25.0), (18.5, 25.0)], w)
write(im, "ic_mic")

# Stop: a rounded square
im, d = canvas()
d.rounded_rectangle((*P(6.0, 6.0), *P(22.0, 22.0)), radius=int(3.5 * K), fill=255)
write(im, "ic_stop")

# App: a chat bubble with a tail at the lower left
im, d = canvas()
d.rounded_rectangle((*P(3.0, 4.0), *P(25.0, 20.0)), radius=int(5.0 * K), fill=255)
d.polygon([P(7.0, 18.0), P(6.0, 25.5), P(14.0, 19.0)], fill=255)
write(im, "ic_app")

# Terminal: a prompt, > and _
im, d = canvas()
w = int(2.8 * K)
stroke(d, [(4.5, 7.0), (12.0, 14.0), (4.5, 21.0)], w)
stroke(d, [(15.0, 21.0), (23.5, 21.0)], w)
write(im, "ic_term")

NAMES = ("ic_mic", "ic_stop", "ic_return", "ic_cmd", "ic_app", "ic_term")
sheet = Image.new("RGB", (len(NAMES) * 80, 80), "#0B0B0A")
for i, n in enumerate(NAMES):
    ic = Image.open(os.path.join(OUT, f"{n}.png")).resize((56, 56), Image.LANCZOS)
    t = Image.new("RGBA", ic.size, (237, 234, 228, 255)); t.putalpha(ic.getchannel("A"))
    sheet.paste(t, (i * 80 + 12, 12), t)
sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(os.path.join(OUT, "preview.png"))
print("ok")
