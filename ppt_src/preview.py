# -*- coding: utf-8 -*-
"""Vẽ lại bộ ops bằng PIL để kiểm tra bố cục (tràn chữ, chồng lấn) trước khi
xuất .pptx. Dùng đúng font Arial/Calibri trên máy nên số đo sát PowerPoint."""
import os, sys
from PIL import Image, ImageDraw
from layout import build_all
from measure import lay, px as PX, DPI
from deck_content import SW, SH

sys.stdout.reconfigure(encoding="utf-8")


def render(ops, path, report):
    img = Image.new("RGB", (PX(SW), PX(SH)), "white")
    d = ImageDraw.Draw(img)
    for o in ops:
        if o["op"] == "arrow":
            x0, y0 = PX(o["x"]), PX(o["y"])
            x1, y1 = PX(o["x"] + o["w"]), PX(o["y"] + o["h"])
            mx = (x0 + x1) // 2; th = (x1 - x0) // 3
            d.polygon([(mx - th, y0), (mx + th, y0), (mx + th, y1 - (x1 - x0) // 2),
                       (x1, y1 - (x1 - x0) // 2), (mx, y1),
                       (x0, y1 - (x1 - x0) // 2), (mx - th, y1 - (x1 - x0) // 2)],
                      fill="#" + o["fill"])
        elif o["op"] in ("rect", "ellipse", "rectline"):
            box = [PX(o["x"]), PX(o["y"]), PX(o["x"] + o["w"]), PX(o["y"] + o["h"])]
            fill = "#" + o["fill"] if o.get("fill") else None
            line = "#" + o["outline"] if o.get("outline") else None
            if o["op"] == "ellipse":
                d.ellipse(box, fill=fill, outline=line, width=2)
            else:
                d.rectangle(box, fill=fill, outline=line, width=2)
        elif o["op"] == "image":
            im = Image.open(o["path"]).convert("RGB")
            im = im.resize((PX(o["w"]), PX(o["h"])))
            img.paste(im, (PX(o["x"]), PX(o["y"])))
        elif o["op"] == "text":
            lines, total = lay(o["paras"], o["w"])
            if total > o["h"] + 0.02:
                report.append(f"  TRÀN: hộp ({o['x']:.2f},{o['y']:.2f}) "
                              f"cao {o['h']:.2f}in nhưng chữ cần {total:.2f}in "
                              f"— {o['paras'][0]['text'][:45]!r}")
            y = o["y"] + (max(0.0, o["h"] - total) / 2 if o["valign"] == "m" else 0)
            for (ln, f, p, ind, lh) in lines:
                tw = d.textlength(ln, font=f)
                if p["align"] == "c":
                    x = o["x"] + (o["w"] - tw / DPI) / 2
                else:
                    x = o["x"] + ind
                d.text((PX(x), PX(y)), ln, font=f, fill="#" + p["color"])
                y += lh
    img.save(path)


if __name__ == "__main__":
    img_dir = sys.argv[1] if len(sys.argv) > 1 else None
    os.makedirs("prev", exist_ok=True)
    slides = build_all(img_dir)
    problems = 0
    for i, ops in enumerate(slides, 1):
        rep = []
        render(ops, f"prev/p{i:02d}.png", rep)
        if rep:
            problems += len(rep)
            print(f"Slide {i}:")
            print("\n".join(rep))
    print(f"\nĐã vẽ {len(slides)} slide. Số hộp bị tràn: {problems}")
