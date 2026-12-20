# -*- coding: utf-8 -*-
"""Xuất bộ ops ra file .pptx bằng python-pptx."""
import sys, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

from layout import build_all, NOTES
from measure import HANG, BULLET
from deck_content import SW, SH, OUTLINE_PT

sys.stdout.reconfigure(encoding="utf-8")

ALIGN = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER}
ANCH = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE}


def C(h):
    return RGBColor.from_string(h)


def add_shape(slide, o):
    kind = {"ellipse": MSO_SHAPE.OVAL,
            "arrow": MSO_SHAPE.DOWN_ARROW}.get(o["op"], MSO_SHAPE.RECTANGLE)
    s = slide.shapes.add_shape(kind, Inches(o["x"]), Inches(o["y"]),
                               Inches(o["w"]), Inches(o["h"]))
    s.shadow.inherit = False
    if o.get("fill"):
        s.fill.solid()
        s.fill.fore_color.rgb = C(o["fill"])
    else:
        s.fill.background()
    if o.get("outline"):
        s.line.color.rgb = C(o["outline"])
        s.line.width = Pt(o.get("line_w") or OUTLINE_PT)
    else:
        s.line.fill.background()
    s.text_frame.word_wrap = True
    return s


def add_text(slide, o):
    tb = slide.shapes.add_textbox(Inches(o["x"]), Inches(o["y"]),
                                  Inches(o["w"]), Inches(o["h"]))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = ANCH[o["valign"]]
    for i, p in enumerate(o["paras"]):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = ALIGN[p["align"]]
        para.space_after = Pt(p["space_after"])
        if p["bullet"]:
            pPr = para._p.get_or_add_pPr()
            pPr.set("marL", str(int(Inches(HANG))))
            pPr.set("indent", str(-int(Inches(HANG))))
        r = para.add_run()
        r.text = (BULLET + p["text"]) if p["bullet"] else p["text"]
        f = r.font
        f.name = p["font"]
        f.size = Pt(p["size"])
        f.bold = p["bold"]
        f.italic = p["italic"]
        f.color.rgb = C(p["color"])
    return tb


def build(out_path, img_dir=None):
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    blank = prs.slide_layouts[6]
    for idx, ops in enumerate(build_all(img_dir), 1):
        sl = prs.slides.add_slide(blank)
        for o in ops:
            if o["op"] in ("rect", "ellipse", "rectline", "arrow"):
                add_shape(sl, o)
            elif o["op"] == "image":
                sl.shapes.add_picture(o["path"], Inches(o["x"]), Inches(o["y"]),
                                      Inches(o["w"]), Inches(o["h"]))
            elif o["op"] == "text":
                add_text(sl, o)
        if idx in NOTES:
            sl.notes_slide.notes_text_frame.text = NOTES[idx]
    prs.save(out_path)
    print("Đã ghi", out_path)


if __name__ == "__main__":
    out = sys.argv[1]
    img_dir = sys.argv[2] if len(sys.argv) > 2 else None
    build(out, img_dir)
