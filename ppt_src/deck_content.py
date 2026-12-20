# -*- coding: utf-8 -*-
"""Nội dung + hình học của bộ slide bảo vệ đồ án. Dùng chung cho build_pptx.py và preview.py."""

SW, SH = 13.333, 7.5          # inch, 16:9

# ---- bảng màu pastel, viền đen (theo form deck DACN) ----
ICE      = "C9E7E7"
BLUE     = "AFC9E8"
LAVENDER = "D9CCEC"
PEACH    = "F2D6C2"
GREEN    = "DCE8C0"
YELLOW   = "F7EFC3"
PINK     = "F8D4DC"
WHITE    = "FFFFFF"
BLACK    = "000000"
GREYTXT  = "4A4A4A"
IMGFILL  = "F3F3F3"

OUTLINE_PT = 1.25

# ---- khung trang trí dùng cho mọi slide nội dung ----
FRAME = [
    # (x, y, w, h, fill)
    (0.13, 0.13, 4.30, 0.52, ICE),
    (4.43, 0.13, 4.30, 0.52, GREEN),
    (8.73, 0.13, 3.10, 0.52, YELLOW),
    (0.13, 0.65, 0.52, 3.00, ICE),
    (0.13, 3.65, 0.52, 3.20, BLUE),
    (12.68, 0.80, 0.52, 6.05, PINK),
    (0.13, 6.85, 4.30, 0.52, BLUE),
    (4.43, 6.85, 4.30, 0.52, GREEN),
    (8.73, 6.85, 4.47, 0.52, YELLOW),
]
CIRCLE_DECO = (12.30, 4.35, 1.30, 1.30, LAVENDER)   # nằm sau thẻ trắng, chỉ ló ra bên phải
PAGEBOX     = (11.95, 0.08, 1.25, 0.72, BLUE)

CARD   = (0.78, 0.90, 11.82, 5.80)      # thẻ trắng
TBAND  = (0.78, 0.90, 11.82, 0.92)      # dải tiêu đề
CX, CY = 1.05, 2.05                     # gốc vùng nội dung
CW, CH = 11.28, 4.40                    # kích thước vùng nội dung

TITLE_FONT = "Arial"
BODY_FONT  = "Calibri"

TITLE_SIZE   = 32
H2_SIZE      = 18
BODY_SIZE    = 16
CARDTTL_SIZE = 17
CARDBODY_SIZE = 14
CAP_SIZE     = 14

# =====================================================================
#  NỘI DUNG
# =====================================================================

TITLE_SLIDE = {
    "title": "XÂY DỰNG PHẦN MỀM QUẢN LÝ BÀI THI\nPHỤC VỤ CÔNG TÁC ĐÀO TẠO VÀ CHỈ ĐẠO TUYẾN\nTẠI BỆNH VIỆN NHI ĐỒNG 2",
    "lines": [
        "Giảng viên hướng dẫn:  TS. Dương Thị Thúy Nga",
        "Sinh viên thực hiện:  Võ Huỳnh Phúc Huy  —  MSSV 1150080055",
        "Lớp: 11_ĐH_THMT        Khoá: 2022 – 2026",
    ],
}

TEXT_SLIDES = {
    2: ("Giới thiệu đề tài", [
        ("Đặt vấn đề:", [
            "Thi giấy, chấm bằng bảng tính",
            "Tốn người và thời gian tổ chức",
            "Khó kiểm soát gian lận",
            "Không tra cứu lại được dữ liệu cũ",
        ]),
        ("Giải pháp:", [
            "Số hoá trọn vòng đời kỳ thi",
            "Bám đúng cơ cấu khoa/phòng ban",
            "Chống gian lận, giám sát thời gian thực",
            "Chấm tự động, AI hỗ trợ tự luận",
        ]),
    ]),
    3: ("Mục tiêu và phạm vi", [
        ("Mục tiêu:", [
            "Ngân hàng câu hỏi trắc nghiệm và tự luận",
            "Sinh đề ngẫu nhiên, không trùng câu hỏi",
            "Thi trực tuyến, chống gian lận, tự lưu bài",
            "Chấm bán tự động, AI hỗ trợ tự luận",
            "Thống kê, báo cáo và nhật ký truy vết",
        ]),
        ("Phạm vi:", [
            "Đơn vị: Bệnh viện Nhi Đồng 2",
            "Vai trò: Quản trị, Quản lý khoa, Thí sinh",
            "Nền tảng: ứng dụng web",
            "Dừng ở môi trường phát triển",
        ]),
    ]),
    5: ("Kiến trúc hệ thống", [
        ("Ba tầng chính:", [
            "Trình diễn — React 19 (SPA)",
            "Ứng dụng — ASP.NET Core Web API",
            "Dữ liệu — SQL Server + EF Core 8",
        ]),
        ("Nguyên tắc:", [
            "Phân lớp Controller → Service → Repository",
            "HTTP/JSON cho nghiệp vụ thông thường",
            "SignalR cho giám sát và thông báo",
            "Kiểm soát truy cập đặt ở tầng nghiệp vụ",
        ]),
    ]),
    13: ("Hạn chế và hướng phát triển", [
        ("Những việc chưa làm được:", [
            "Độ chính xác của chấm AI chưa được đánh giá định lượng",
            "Bộ kiểm thử đơn vị backend còn mỏng so với quy mô nghiệp vụ",
            "Thống kê chưa có báo cáo so sánh kết quả giữa các khoa",
            "Chưa bổ sung HTTP security header; giới hạn tốc độ đọc sai IP khi chạy sau reverse proxy",
            "Chưa được triển khai trên hạ tầng production thực tế",
        ]),
        ("Hướng phát triển — tương ứng từng hạn chế ở trên:", [
            "Đối chiếu điểm AI với điểm người chấm trên cùng một tập dữ liệu",
            "Mở rộng kiểm thử cho chấm điểm, quản lý phiên thi và thống kê",
            "Thêm báo cáo so sánh giữa các khoa, xu hướng điểm và độ khó từng câu",
            "Bổ sung security header, đọc đúng IP gốc, chuyển token sang httpOnly cookie",
            "Triển khai production và xây dựng ứng dụng di động cho thí sinh",
        ]),
    ]),

}

TRIPLE_SLIDES = {
    4: ("Công nghệ sử dụng", [
        ("Phía máy chủ", [
            ".NET 8 / ASP.NET Core",
            "Entity Framework Core 8",
            "SQL Server",
            "SignalR",
            "JWT + BCrypt",
        ]),
        ("Phía máy khách", [
            "React 19 + TypeScript",
            "Redux Toolkit, React Router 7",
            "TailwindCSS 4 + Radix UI",
            "Vite",
        ]),
        ("Dịch vụ và công cụ", [
            "Google Gemini — chấm tự luận",
            "ClosedXML — Excel",
            "MailKit — email OTP",
            "xUnit, Playwright",
            "Git, Swagger",
        ]),
    ]),
    12: ("Kết quả đạt được", [
        ("Quy mô dữ liệu thật", [
            "41 tài khoản · 62 khoa/phòng",
            "243 câu hỏi trong ngân hàng",
            "9 kỳ thi · 28 đề thi đã sinh",
            "34 bài thi đã chấm",
        ]),
        ("Chức năng", [
            "5 module nghiệp vụ cốt lõi",
            "Thêm 2 module ngoài cam kết",
            "Phục vụ đủ 3 nhóm vai trò",
        ]),
        ("Kỹ thuật và bảo mật", [
            "Backend là API thuần, phân lớp rõ",
            "Phân quyền hai lớp nhất quán",
            "Đáp án không lọt ra luồng thí sinh",
            "Cập nhật đồng thời đã kiểm chứng",
        ]),
    ]),
}

CARD_SLIDES = {
    6: ("Các chức năng chính", 1, [
        ("Người dùng và phân quyền", [
            "4 vai trò người dùng",
            "Phân quyền theo vai và theo khoa",
            "JWT, mật khẩu băm BCrypt",
            "Đặt lại mật khẩu, khoá tài khoản",
        ]),
        ("Ngân hàng câu hỏi", [
            "Trắc nghiệm và tự luận",
            "Phân loại theo khoa và độ khó",
            "Nhập hàng loạt từ Excel, Word",
            "Kiểm tra trùng trước khi ghi",
        ]),
        ("Kỳ thi và sinh đề", [
            "Khai báo thời gian, ngưỡng đạt",
            "Sinh đề theo ma trận",
            "Các đề không trùng câu hỏi",
            "Phân công theo khoa hoặc danh sách",
        ]),
    ]),
    7: ("Các chức năng chính", 4, [
        ("Thi trực tuyến và chống gian lận", [
            "Toàn màn hình, đếm ngược",
            "Tự lưu đáp án liên tục",
            "Phát hiện 7 hành vi gian lận",
            "Quá 6 lần thì kết thúc bài thi",
        ]),
        ("Chấm điểm và hỗ trợ AI", [
            "Trắc nghiệm chấm tự động",
            "Tự luận chấm tay hoặc nhờ AI",
            "Hai chế độ: tự chốt / người duyệt",
            "Công bố điểm lẻ hoặc cả kỳ",
        ]),
        ("Kết quả, thống kê, truy vết", [
            "Giám sát thi thời gian thực",
            "Thống kê theo khoa và kỳ thi",
            "Xuất kết quả ra Excel",
            "Nhật ký mọi thao tác đổi dữ liệu",
        ]),
    ]),
}

IMAGE_SLIDES = {
    8: ("Giao diện hệ thống", [
        ("Ngân hàng câu hỏi", "questions.png", [
            "Lọc theo khoa, thể loại, độ khó",
            "Thêm, sửa, xoá, đính kèm ảnh",
            "Nhập hàng loạt từ Excel, Word",
        ]),
        ("Tổ chức kỳ thi và sinh đề", "kythi.png", [
            "Khai báo thời gian, ngưỡng đạt",
            "Sinh đề theo ma trận",
            "Từ chối khi ngân hàng không đủ câu",
        ]),
    ]),
    9: ("Giao diện hệ thống", [
        ("Màn hình làm bài thi", "examtaking.png", [
            "Toàn màn hình, đồng hồ đếm ngược",
            "Đáp án lưu liên tục về máy chủ",
            "Cảnh báo gian lận, đếm n/6 lần",
        ]),
        ("Giám sát thời gian thực", "monitor.png", [
            "Số thí sinh đang thi và số vi phạm",
            "Cập nhật tức thì qua SignalR",
            "Thấy tiến độ từng thí sinh",
        ]),
    ]),
    10: ("Giao diện hệ thống", [
        ("Chấm tự luận bằng AI", "aigrading.png", [
            "AI đề xuất điểm kèm lý giải",
            "Chế độ gợi ý: người chấm xác nhận",
            "Chế độ tự chốt: cho khối lượng lớn",
        ]),
        ("Kết quả và xuất báo cáo", "results.png", [
            "Đạt, Không đạt, Chưa xác định",
            "Công bố lẻ hoặc cả kỳ thi",
            "Xuất danh sách ra Excel",
        ]),
    ]),
}

CONCLUSION = ("Kết luận", [
    ("Kết quả:", [
        "Hoàn thành đầy đủ mục tiêu đề cương",
        "Hệ thống chạy ổn định trên dữ liệu thật",
    ]),
    ("Bài học rút ra:", [
        "Kiểm thử dữ liệu thật phát hiện lỗi đọc mã không thấy",
        "Lỗi đi theo mẫu — rà soát theo mẫu",
        "Ràng buộc giao diện không thay được kiểm tra backend",
        "Đưa AI vào, giữ quyền quyết định cho người dùng",
    ]),
    ("Ý nghĩa thực tiễn:", [
        "Giảm công tổ chức, kiểm soát được gian lận",
        "Áp dụng được cho đơn vị cùng mô hình",
    ]),
])

THANKS = "Cảm ơn thầy cô và\ncác bạn đã lắng nghe"


# ===================== nội dung bổ sung cho bản thiết kế mới =====================

# Slide 11 — bốn con số lớn thay cho gạch đầu dòng
TEST_STATS = [
    ("11/11", "ca kiểm thử đơn vị đạt", "xUnit"),
    ("21/22", "kịch bản giao diện đạt", "Playwright, 12 tệp"),
    ("0", "lỗi biên dịch", "backend và frontend"),
    ("5", "đợt rà soát bảo mật", "theo từng nhóm mẫu lỗi"),
]
TEST_NOTE = [
    "Ca chưa đạt duy nhất là chấm tự luận bằng AI — phụ thuộc hạn mức 20 lượt/ngày của gói Gemini miễn phí, không phải lỗi logic.",
    "Đã khắc phục qua các đợt rà soát: vượt quyền theo khoa, rò rỉ khoá API ra log, lỗi quy tắc đạt/không đạt.",
]

# Slide 5 — sơ đồ ba tầng
KIEN_TRUC = [
    ("Tầng trình diễn", "React 19 — Single Page Application chạy trên trình duyệt"),
    ("Tầng ứng dụng", "ASP.NET Core Web API trên .NET 8\nController → Service → Repository"),
    ("Tầng dữ liệu", "SQL Server, truy xuất qua Entity Framework Core 8"),
]
KIEN_TRUC_NOTE = [
    ("Giao tiếp", "HTTP/JSON cho nghiệp vụ thông thường; WebSocket qua SignalR cho giám sát thi và thông báo thời gian thực"),
    ("Nguyên tắc", "Toàn bộ kiểm soát truy cập đặt ở tầng nghiệp vụ, không phụ thuộc giao diện"),
]
