# -*- coding: utf-8 -*-
"""Bộ dựng bố cục dùng chung: sinh ra danh sách thao tác vẽ (ops),
sau đó build_pptx.py đổ vào python-pptx còn preview.py vẽ lại bằng PIL.
Nhờ dùng chung nguồn này, ảnh xem trước phản ánh đúng file .pptx."""

from deck_content import *
from measure import height, HANG, BULLET


def rect(ops, x, y, w, h, fill, outline=True, shape="rect"):
    ops.append(dict(op=shape, x=x, y=y, w=w, h=h, fill=fill,
                    outline=BLACK if outline else None))


def para(text, size, bold=False, italic=False, color=BLACK, bullet=False,
         align="l", space_after=0, font=None):
    return dict(text=text, size=size, bold=bold, italic=italic, color=color,
                bullet=bullet, align=align, space_after=space_after,
                font=font or BODY_FONT)


def textbox(ops, x, y, w, h, paras, valign="t"):
    # khoảng cách sau đoạn cuối chỉ làm lệch tâm, bỏ đi
    if paras:
        paras = list(paras[:-1]) + [dict(paras[-1], space_after=0)]
    ops.append(dict(op="text", x=x, y=y, w=w, h=h, paras=paras, valign=valign))


# ---------------------------------------------------------------- khung nền
def frame(ops, page_no, title):
    for (x, y, w, h, c) in FRAME:
        rect(ops, x, y, w, h, c)
    cx, cy, cw, ch, cc = CIRCLE_DECO
    rect(ops, cx, cy, cw, ch, cc, shape="ellipse")      # vẽ trước thẻ trắng
    rect(ops, *CARD, WHITE)
    rect(ops, *TBAND, PEACH)
    textbox(ops, TBAND[0], TBAND[1], TBAND[2], TBAND[3],
            [para(title, TITLE_SIZE, bold=True, italic=True, align="c",
                  font=TITLE_FONT)], valign="m")
    px, py, pw, ph, pc = PAGEBOX
    rect(ops, px, py, pw, ph, pc)
    textbox(ops, px, py, pw, ph,
            [para(str(page_no), 14, bold=True, align="c")], valign="m")


# ---------------------------------------------------------------- các slide
def slide_title():
    ops = []
    for (x, y, w, h, c) in FRAME:
        rect(ops, x, y, w, h, c)
    # khối trang trí lớn cho trang bìa
    rect(ops, 0.65, 0.65, 2.40, 2.40, ICE)
    rect(ops, 10.90, 4.10, 1.78, 2.75, GREEN)
    rect(ops, 11.35, 0.90, 1.30, 1.30, LAVENDER, shape="ellipse")
    rect(ops, 0.65, 5.05, 1.80, 1.80, LAVENDER, shape="ellipse")

    lines = TITLE_SLIDE["title"].split("\n")
    tw = 10.70
    ps = [para(ln, 30, bold=True, italic=True, align="c", font=TITLE_FONT,
               space_after=8) for ln in lines]
    th = height(ps, tw)
    bx, bw = 1.10, tw + 0.60
    by, bh = 1.30, th + 0.80
    rect(ops, bx, by, bw, bh, PEACH)
    textbox(ops, bx + 0.30, by, tw, bh, ps, valign="m")

    ips = [para(ln, 17, align="l", space_after=9) for ln in TITLE_SLIDE["lines"]]
    iw = 7.70
    ih = height(ips, iw)
    ix, iy = 2.70, by + bh + 0.55
    rect(ops, ix, iy, iw + 0.80, ih + 0.70, WHITE)
    textbox(ops, ix + 0.40, iy, iw, ih + 0.70, ips, valign="m")
    return ops


def slide_two_blocks(page, title, blocks, body_size=BODY_SIZE):
    """Các khối tiêu-đề-nhỏ + danh sách, xếp dọc, giãn cách đều theo nội dung thật."""
    ops = []
    frame(ops, page, title)
    built = []
    for (head, items) in blocks:
        ps = [para(head, H2_SIZE, bold=True, space_after=7)]
        for it in items:
            ps.append(para(it, body_size, bullet=True, space_after=4))
        built.append((ps, height(ps, CW)))
    total = sum(h for _, h in built)
    n = len(built)
    gap = min(0.85, max(0.26, (CH - total) / max(1, n - 1))) if n > 1 else 0
    y = CY + max(0.0, (CH - total - gap * (n - 1)) / 2)   # căn giữa theo chiều dọc
    for ps, h in built:
        textbox(ops, CX, y, CW, h + 0.02, ps)
        y += h + gap
    return ops


def slide_three_blocks(page, title, blocks):
    """Ba cột, mỗi cột một tiêu đề nhỏ trên nền màu nhạt."""
    ops = []
    frame(ops, page, title)
    gap = 0.30
    w = (CW - 2 * gap) / 3
    tints = [ICE, GREEN, PEACH]
    bodies = [[para(it, CARDBODY_SIZE, bullet=True, space_after=6) for it in items]
              for _, items in blocks]
    inner = w - 0.36
    box_h = min(CH, 0.80 + max(height(b, inner) for b in bodies) + 0.26)
    top = CY + (CH - box_h) / 2
    for i, (head, items) in enumerate(blocks):
        x = CX + i * (w + gap)
        rect(ops, x, top, w, box_h, WHITE)
        rect(ops, x, top, w, 0.62, tints[i])
        textbox(ops, x, top, w, 0.62,
                [para(head, CARDTTL_SIZE, bold=True, align="c")], valign="m")
        textbox(ops, x + 0.18, top + 0.80, inner, box_h - 0.95, bodies[i])
    return ops


def slide_cards(page, title, start_no, cards):
    """Ba thẻ có vòng tròn đánh số nhô lên trên — đúng form deck gốc."""
    ops = []
    frame(ops, page, title)
    gap = 0.30
    w = (CW - 2 * gap) / 3
    tints = [ICE, PEACH, GREEN]
    bodies = [[para(it, CARDBODY_SIZE, bullet=True, space_after=6) for it in items]
              for _, items in cards]
    heads = [[para(hd, CARDTTL_SIZE, bold=True, align="c")] for hd, _ in cards]
    inner = w - 0.36
    head_h = max(height(h_, w - 0.32) for h_ in heads)
    h = min(CH - 0.42, 0.50 + head_h + 0.22
            + max(height(b, inner) for b in bodies) + 0.26)
    top = CY + 0.42 + (CH - 0.42 - h) / 2
    for i, (head, items) in enumerate(cards):
        x = CX + i * (w + gap)
        rect(ops, x, top, w, h, WHITE)
        d = 0.80
        rect(ops, x + w / 2 - d / 2, top - d / 2, d, d, tints[i], shape="ellipse")
        textbox(ops, x + w / 2 - d / 2, top - d / 2, d, d,
                [para(str(start_no + i), 24, bold=True, italic=True, align="c",
                      font=TITLE_FONT)], valign="m")
        textbox(ops, x + 0.16, top + 0.50, w - 0.32, head_h, heads[i], valign="m")
        body_y = top + 0.50 + head_h + 0.22
        textbox(ops, x + 0.18, body_y, inner, top + h - 0.14 - body_y, bodies[i])
    return ops


def slide_images(page, title, panels, img_dir):
    """Hai bảng: ảnh chụp màn hình phía trên, chú thích phía dưới."""
    import os
    ops = []
    frame(ops, page, title)
    gap = 0.30
    w = (CW - gap) / 2
    img_h = 2.80
    for i, (head, fname, caps) in enumerate(panels):
        x = CX + i * (w + gap)
        textbox(ops, x, CY, w, 0.34,
                [para(head, H2_SIZE, bold=True, align="c")], valign="m")
        iy = CY + 0.40
        path = os.path.join(img_dir, fname) if img_dir else None
        if path and os.path.exists(path):
            ops.append(dict(op="image", x=x, y=iy, w=w, h=img_h, path=path))
            rect(ops, x, iy, w, img_h, None, outline=True, shape="rectline")
        else:
            rect(ops, x, iy, w, img_h, IMGFILL)
            textbox(ops, x + 0.2, iy + img_h / 2 - 0.35, w - 0.4, 0.70,
                    [para("[Ảnh chụp màn hình]", 15, bold=True, align="c",
                          color=GREYTXT),
                     para(head, 13, align="c", color=GREYTXT)], valign="m")
        cy2 = iy + img_h + 0.14
        ps = [para(c, CAP_SIZE, bullet=True, space_after=4) for c in caps]
        textbox(ops, x, cy2, w, CY + CH - cy2, ps)
    return ops


def slide_thanks(page):
    ops = []
    for (x, y, w, h, c) in FRAME:
        rect(ops, x, y, w, h, c)
    rect(ops, 11.95, 4.90, 1.40, 1.40, LAVENDER, shape="ellipse")
    rect(ops, 1.80, 2.10, 9.80, 3.30, PEACH)
    textbox(ops, 2.10, 2.10, 9.20, 3.30,
            [para(ln, 44, bold=True, italic=True, align="c", font=TITLE_FONT,
                  space_after=8)
             for ln in THANKS.split("\n")], valign="m")
    px, py, pw, ph, pc = PAGEBOX
    rect(ops, px, py, pw, ph, pc)
    textbox(ops, px, py, pw, ph, [para(str(page), 14, bold=True, align="c")],
            valign="m")
    return ops


# ---------------------------------------------------------------- tổng hợp
def build_all(img_dir=None):
    slides = []
    slides.append(slide_title())
    slides.append(slide_two_blocks(2, *TEXT_SLIDES[2]))
    slides.append(slide_two_blocks(3, *TEXT_SLIDES[3]))
    slides.append(slide_three_blocks(4, *TRIPLE_SLIDES[4]))
    slides.append(slide_two_blocks(5, *TEXT_SLIDES[5]))
    slides.append(slide_cards(6, *CARD_SLIDES[6]))
    slides.append(slide_cards(7, *CARD_SLIDES[7]))
    slides.append(slide_images(8, *IMAGE_SLIDES[8], img_dir=img_dir))
    slides.append(slide_images(9, *IMAGE_SLIDES[9], img_dir=img_dir))
    slides.append(slide_images(10, *IMAGE_SLIDES[10], img_dir=img_dir))
    slides.append(slide_three_blocks(11, *TRIPLE_SLIDES[12]))
    slides.append(slide_two_blocks(12, *TEXT_SLIDES[13], body_size=14))
    slides.append(slide_two_blocks(13, *CONCLUSION, body_size=15))
    slides.append(slide_thanks(14))
    return slides


NOTES = {
    1: 'Chào hội đồng. Em xin trình bày đồ án: Xây dựng phần mềm quản lý bài thi phục vụ công tác đào tạo và chỉ đạo tuyến tại Bệnh viện Nhi Đồng 2.',
    2: 'Hiện nhiều bệnh viện vẫn thi trên giấy, chấm bài và tổng hợp kết quả bằng bảng tính. Cách này tốn thời gian và nhân lực khi quy mô nhân sự lớn, khó kiểm soát gian lận trong phòng thi, và gần như không tra cứu thống kê lại được dữ liệu lịch sử. Các nền tảng thi trực tuyến phổ biến thì hướng tới trường học nên không mô hình hoá được cơ cấu khoa/phòng ban của bệnh viện — đây là khoảng trống đề tài hướng tới.',
    3: 'Năm mục tiêu cụ thể. Dừng lại ở mục tiêu chấm bán tự động vì đây là điểm khác biệt. Về phạm vi: hệ thống được xây dựng và kiểm thử trên môi trường phát triển, chưa bao gồm triển khai hạ tầng production.',
    4: 'Không đọc hết danh sách. Nhấn ba ý: .NET 8 và React 19 đều là bản có hỗ trợ dài hạn; SignalR lo phần thời gian thực; Gemini chỉ đóng vai trò hỗ trợ, không quyết định điểm.',
    5: 'Kiến trúc client-server, tách hoàn toàn backend và frontend. Backend phân lớp Controller – Service – Repository. Điểm quan trọng: mọi quy tắc kiểm soát truy cập đều đặt ở tầng nghiệp vụ, vì ẩn một nút trên giao diện không ngăn được ai đó gọi thẳng API.',
    6: 'Ba chức năng nền. Nhấn mạnh phân quyền hai lớp — theo vai trò và theo phạm vi khoa. Em đã rà soát và vá mười vị trí mà trước đây một tài khoản quản lý khoa chưa được gán khoa sẽ đọc được toàn bộ người dùng và cả ngân hàng câu hỏi kèm đáp án của mọi khoa.',
    7: 'Ba chức năng lõi. Hệ thống theo dõi bảy hành vi: chuyển tab, mất tiêu điểm cửa sổ, chuột phải, sao chép, F12, tải lại trang, thoát toàn màn hình. Nhấn hai chế độ chấm AI và lý do mặc định là chế độ có người duyệt: điểm thi liên quan tới xếp loại nhân viên.',
    8: 'Ngân hàng câu hỏi gắn ba thuộc tính quyết định việc sinh đề: khoa, thể loại, độ khó. Nhập hàng loạt hỗ trợ cả Excel và Word, luôn qua bước xem trước và kiểm tra trùng lặp.',
    9: 'Phần ấn tượng nhất. Màn hình làm bài chạy toàn màn hình, đáp án được lưu tạm liên tục nên mất mạng giữa giờ thi vẫn vào lại được. Trang giám sát cập nhật tức thì qua SignalR, không cần tải lại trang.',
    10: 'AI đối chiếu bài làm với đáp án gợi ý đã khai ở ngân hàng câu hỏi rồi đề xuất điểm kèm lý giải. Kết quả có ba trạng thái: Đạt, Không đạt, và Chưa xác định khi kỳ thi chưa khai ngưỡng đạt.',
    11: 'Các con số quy mô đều là dữ liệu thật đang chạy trong hệ thống, không phải dữ liệu mẫu. Nhấn hai module làm thêm ngoài cam kết là đăng ký dự thi công khai và thông báo thời gian thực. NẾU HỘI ĐỒNG HỎI VỀ KIỂM THỬ: kiểm thử đơn vị xUnit 11/11 ca đạt; kiểm thử giao diện đầu-cuối Playwright 22 kịch bản trong 12 tệp, hiện đạt 21/22 — ca còn lại là chấm AI, phụ thuộc hạn mức 20 lượt mỗi ngày của gói Gemini miễn phí chứ không phải lỗi logic; biên dịch backend 0 lỗi, frontend không cảnh báo.',
    12: 'Chủ động nêu hạn chế trước khi hội đồng hỏi — đây là điểm cộng chứ không phải điểm trừ. Hai khối xếp theo đúng thứ tự tương ứng: hạn chế thứ nhất ứng với hướng phát triển thứ nhất, và cứ thế. Nói rõ là từng hạn chế đều đã có hướng xử lý cụ thể chứ không phải nêu ra cho có.',
    13: 'Ba bài học đều rút ra từ lỗi thật gặp trong quá trình làm, nếu hội đồng hỏi thì kể được câu chuyện cụ thể.',
    14: 'Cảm ơn và mời đặt câu hỏi.',
}
