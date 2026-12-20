Bộ sinh file BaoVe_DoAn_BanTayVang.pptx
=======================================
Dùng khi muốn sửa nội dung slide hoặc chèn ảnh chụp màn hình mà không phải
chỉnh tay trong PowerPoint (chỉnh tay cũng được, file .pptx mở bình thường).

Sửa chữ:      mở deck_content.py
Sửa bố cục:   mở layout.py
Xem thử:      python preview.py            -> ảnh PNG trong thư mục prev/
                                              và cảnh báo nếu chữ tràn hộp
Xuất file:    python build_pptx.py ../BaoVe_DoAn_BanTayVang.pptx

Chèn ảnh chụp màn hình cho slide 8, 9, 10:
  đặt 6 ảnh vào thư mục img/ với đúng tên dưới đây rồi chạy
      python build_pptx.py ../BaoVe_DoAn_BanTayVang.pptx img
      python preview.py img        (xem lại trước khi dùng)

  questions.png    Ngân hàng câu hỏi        (/admin/questions)
  kythi.png        Trang chi tiết kỳ thi    (/admin/ky-thi -> bấm tên kỳ thi)
  examtaking.png   Màn hình làm bài thi     (/exam/:id)
  monitor.png      Giám sát thời gian thực  (/admin/ky-thi/:id/monitor)
  aigrading.png    Chấm tự luận bằng AI     (/admin/grading/bulk)
  results.png      Kết quả thi              (/admin/results)

  Ảnh nên cắt theo tỉ lệ ngang khoảng 2:1 (ví dụ 1600x815) cho khỏi méo.
  Nhớ che hoặc thay tên thật của nhân viên bệnh viện trước khi đưa lên slide.
