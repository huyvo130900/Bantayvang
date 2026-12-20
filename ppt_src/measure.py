# -*- coding: utf-8 -*-
"""Đo chiều cao thật của khối văn bản bằng font Arial/Calibri trên máy,
để layout.py tự co giãn hộp thay vì đoán."""
from PIL import Image, ImageDraw, ImageFont

DPI = 144.0
LINE = 1.21
HANG = 0.22
BULLET = "–  "

FDIR = "C:/Windows/Fonts/"
FONTS = {
    ("Arial", 0, 0): "arial.ttf",     ("Arial", 1, 0): "arialbd.ttf",
    ("Arial", 0, 1): "ariali.ttf",    ("Arial", 1, 1): "arialbi.ttf",
    ("Calibri", 0, 0): "calibri.ttf", ("Calibri", 1, 0): "calibrib.ttf",
    ("Calibri", 0, 1): "calibrii.ttf", ("Calibri", 1, 1): "calibriz.ttf",
}
_fc = {}
_d = ImageDraw.Draw(Image.new("RGB", (8, 8)))


def px(inch):
    return int(round(inch * DPI))


def fnt(name, bold, italic, pt):
    k = (name, int(bold), int(italic), round(pt, 1))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FDIR + FONTS[(name, int(bold), int(italic))],
                                    int(round(pt * DPI / 72.0)))
    return _fc[k]


def wrap(text, font, max_px):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if _d.textlength(t, font=font) <= max_px or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def lay(paras, box_w):
    """-> (danh sách (dòng, font, para, thụt_inch, cao_dòng_inch), tổng cao inch)"""
    out, total = [], 0.0
    for p in paras:
        f = fnt(p["font"], p["bold"], p["italic"], p["size"])
        ind = HANG if p["bullet"] else 0.0
        txt = (BULLET + p["text"]) if p["bullet"] else p["text"]
        lines = wrap(txt, f, px(box_w))
        if p["bullet"] and len(lines) > 1:
            rest = " ".join(lines[1:])
            lines = lines[:1] + wrap(rest, f, px(box_w - ind))
        lh = p["size"] * LINE / 72.0
        for i, ln in enumerate(lines):
            out.append((ln, f, p, 0.0 if i == 0 else ind, lh))
            total += lh
        total += p["space_after"] / 72.0
    return out, total


def height(paras, box_w):
    return lay(paras, box_w)[1]
