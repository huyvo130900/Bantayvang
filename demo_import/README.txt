BỘ FILE DEMO IMPORT — dùng khi quay video bảo vệ
================================================
Tất cả 5 file đã được nhập thử thành công qua đúng giao diện mà anh sẽ bấm
trên camera (30/11/2026). Nội dung hoàn toàn mới, KHÔNG trùng với dữ liệu
đang có, nên khi quay sẽ ra kết quả "thành công" chứ không báo trùng.

Sau khi thử xong, mọi dòng đã được xoá khỏi cơ sở dữ liệu — hiện trạng trở
lại y như trước: 243 câu hỏi, 41 người dùng, khoa Công xa 43 câu.

------------------------------------------------------------------
1) 01_cauhoi_tracnghiem_Congxa.xlsx      → 10 câu trắc nghiệm
------------------------------------------------------------------
Đường đi:  Ngân hàng câu hỏi → "Nhập từ Excel"
Chọn:      Khoa = Công xa  ·  Loại = Trắc nghiệm
Bấm:       "Bắt đầu import"
Kết quả đã kiểm chứng:  Import thành công 10 câu hỏi

Cấu trúc cột (sheet IMPORT_CAU_HOI, bỏ qua dòng tiêu đề):
  1 Nội dung · 2-5 Đáp án A,B,C,D · 6 Đáp án đúng (A/B/C/D) · 7 Độ khó (1/2/3)
Khoa KHÔNG nằm trong file — lấy từ ô chọn trên hộp thoại.

------------------------------------------------------------------
2) 02_cauhoi_tuluan_Congxa.xlsx          → 4 câu tự luận
------------------------------------------------------------------
Đường đi:  Ngân hàng câu hỏi → "Nhập từ Excel"
Chọn:      Khoa = Công xa  ·  Loại = Tự luận
Bấm:       "Xem trước & Sửa"  →  "✓ Xác nhận Import 4 câu"
Kết quả đã kiểm chứng:  Đã import thành công 4 câu hỏi vào ngân hàng

  >> Tự luận đi qua MỘT BƯỚC XEM TRƯỚC, khác trắc nghiệm. Đây là chỗ đáng
     quay: hiện ra bảng cho sửa "Đáp án mẫu" từng câu trước khi ghi.

Cấu trúc cột:  1 Nội dung · 2 Độ khó · 3 Đáp án mẫu (tuỳ chọn)
Độ khó trong file: 2 câu Dễ, 1 Trung bình, 1 Khó.

  >> QUAN TRỌNG: khoa Công xa trước đó có 43 câu nhưng KHÔNG có câu tự luận
     nào. Nhập file này xong mới sinh được đề có câu tự luận, và mới có bài
     để demo chấm AI. Vì vậy hãy nhập file 02 TRƯỚC khi sinh đề.

------------------------------------------------------------------
3) 03_cauhoi_tracnghiem_Congxa.docx      → 5 câu trắc nghiệm (Word)
------------------------------------------------------------------
Đường đi:  Ngân hàng câu hỏi → "Nhập từ Word"
Chọn:      Khoa = Công xa  ·  Hình thức = Trắc nghiệm
Bấm:       "Bắt đầu nhập"
Kết quả đã kiểm chứng:  Import thành công 5/5 câu hỏi từ Word

Quy ước trong file Word:
  "Câu N: ..."     bắt đầu một câu
  "A." "B." ...    phương án; ĐÁP ÁN ĐÚNG ĐƯỢC IN ĐẬM (hoặc gạch chân)
  "Mức độ: ..."    Dễ / Trung bình / Khó
Mở file ra cho hội đồng thấy đáp án đúng là chữ in đậm — ăn điểm.

------------------------------------------------------------------
4) 04_nguoidung_moi.xlsx                 → 6 dòng (5 đúng + 1 CỐ Ý SAI)
------------------------------------------------------------------
Đường đi:  Người dùng → "Nhập từ Excel" → chọn file → "Nhập tài khoản"
Kết quả đã kiểm chứng:  5 Thành công · 1 Thất bại
  "Dòng 7: Mã nhân viên 'CX106' có vai trò Quản lý khoa nhưng thiếu cột
   Khoa/Phòng - bắt buộc phải có khoa quản lý"

  >> Dòng CX106 bị để trống cột Khoa/Phòng CÓ CHỦ ĐÍCH. Đây đúng là lỗi
     bảo mật đã sửa trong đồ án: trước đây dòng này tạo ra một tài khoản
     quản lý khoa không gắn khoa nào, và hệ thống hiểu "không gắn khoa" là
     "không giới hạn" nên tài khoản đó xem được dữ liệu của mọi khoa.
     Trên camera hãy nói đúng câu đó — nó chứng minh cho NFR-02 trong
     báo cáo.

Cột: Tài khoản · Họ tên · Email · Số điện thoại · Khoa/Phòng · Vai trò · Chức danh
Mật khẩu mặc định khi file không có cột mật khẩu: 123456
Vai trò nhận: "Quản trị" → Admin, "Quản lý" → Quản lý khoa,
              "Thí sinh" → Thí sinh, có chữ "ngoài" → Thí sinh ngoài

------------------------------------------------------------------
5) 05_khoaphong_moi.xlsx                 → 3 khoa/phòng mới
------------------------------------------------------------------
Đường đi:  Khoa/Phòng ban → "Nhập từ Excel" → chọn file → "Xác nhận"
Cấu trúc:  Mã Khoa · Tên Khoa · Trạng thái (HoatDong/TamDung) · Mô tả
Ba tên trong file đã được đối chiếu với 65 khoa đang có — không trùng tên
nào, nên khi quay sẽ ra 3/3 thành công.

  >> Cơ chế chống trùng của chức năng này cũng đã được kiểm chứng: khi thử
     với một tên đã tồn tại, hệ thống báo "đã tồn tại — bỏ qua" chứ không
     tạo trùng. Nếu muốn quay luôn cảnh đó, cứ nhập file 05 hai lần: lần
     hai sẽ báo bỏ qua cả 3 dòng.

------------------------------------------------------------------
THỨ TỰ NÊN QUAY
------------------------------------------------------------------
  05 khoa/phòng  →  04 người dùng  →  01 trắc nghiệm  →  02 tự luận
  →  03 Word  →  rồi mới sinh đề thi

Lý do: khoa phải có trước người dùng, câu hỏi phải có trước khi sinh đề,
và câu tự luận phải có trước thì đề mới chứa được câu tự luận để chấm AI.
