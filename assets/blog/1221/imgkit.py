#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shared drawing helpers for 1200x675 blog cards."""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_R = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
FONT_B = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
W, H = 1200, 675


def f(size):
    return ImageFont.truetype(FONT_R, size)


def tw(d, s, font, stroke=0):
    b = d.textbbox((0, 0), s, font=font, stroke_width=stroke)
    return b[2] - b[0]


def wrap(d, s, font, maxw, stroke=0):
    lines, cur = [], ""
    for ch in s:
        t = cur + ch
        if tw(d, t, font, stroke) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def grad(size, c_from, c_to, vertical=True):
    w, h = size
    im = Image.new("RGB", (w, h), c_from)
    d = ImageDraw.Draw(im)
    a = tuple(int(c_from[i:i + 2], 16) for i in (1, 3, 5))
    b = tuple(int(c_to[i:i + 2], 16) for i in (1, 3, 5))
    n = h if vertical else w
    for i in range(n):
        t = i / (n - 1)
        col = tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))
        if vertical:
            d.line([(0, i), (w, i)], fill=col)
        else:
            d.line([(i, 0), (i, h)], fill=col)
    return im


def txt(d, xy, s, size, fill, anchor=None, spacing=8, align="left"):
    font = f(size)
    d.multiline_text(xy, s, font=font, fill=fill, anchor=anchor, spacing=spacing, align=align)


def text_w(d, s, size):
    return tw(d, s, f(size))


def chip(d, x, y, label, size=19, pad=15, fill="#22314a", fg="#dce8fa", border=None, radius=None):
    font = f(size)
    w = tw(d, label, font) + pad * 2
    h = size + int(pad * 1.25)
    r = radius if radius is not None else h / 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=fill, outline=border, width=2)
    d.text((x + pad, y + h / 2 - 1), label, font=font, fill=fg, anchor="lm")
    return w


def panel(d, box, fill, border=None, radius=20, width=2):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=border, width=width if border else 0)


def bullet(d, x, y, label, size=21, color="#e8eef9", dot="#66c0f4", maxw=520, lh=None):
    r = 6
    d.ellipse([x, y + size * 0.42, x + r * 2, y + size * 0.42 + r * 2], fill=dot)
    lines = wrap(d, label, f(size), maxw)
    lh = lh or int(size * 1.42)
    for i, ln in enumerate(lines):
        d.text((x + r * 2 + 12, y + i * lh), ln, font=f(size), fill=color)
    return y + max(1, len(lines)) * lh


def arrow_down(d, cx, y1, y2, color="#66c0f4", w=4):
    d.line([(cx, y1), (cx, y2 - 12)], fill=color, width=w)
    d.polygon([(cx - 10, y2 - 16), (cx + 10, y2 - 16), (cx, y2)], fill=color)


def arrow_right(d, x1, x2, cy, color="#66c0f4", w=4):
    d.line([(x1, cy), (x2 - 12, cy)], fill=color, width=w)
    d.polygon([(x2 - 16, cy - 10), (x2 - 16, cy + 10), (x2, cy)], fill=color)


def save(im, path):
    im.save(path, "PNG", optimize=True)
    print("saved", path, im.size)
