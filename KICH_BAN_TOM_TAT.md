# Kịch bản quay — bản tóm tắt

Khoảng **18–20 phút**. Bản chi tiết đầy đủ lời thoại nằm ở `KICH_BAN_QUAY_VIDEO.md`.

---

## A. Chuẩn bị (5 phút trước khi bấm ghi)

```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\backend_bantayvang\BanTayVang.API; dotnet run --launch-profile http
```

```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\bantayvang-fe; npm run dev
```

- **Hai cửa sổ trình duyệt riêng**: Chrome thường (Admin) + Chrome ẩn danh (Thí sinh). Chung một cửa sổ sẽ đá token của nhau.
- **Mở sẵn thư mục** `demo_import` để kéo file vào cho nhanh.
- **Đừng chạy `npx playwright test`** trước khi quay xong phần chấm AI — nó ăn mất quota Gemini (20 lượt/ngày).
- **Bật ghi trước khi vào màn hình thi.** Alt-Tab lúc đang thi bị tính là một lần gian lận.
- Tắt thông báo Windows, Zalo, Messenger. Zoom trình duyệt 100%.

**Tài khoản**

| Vai | Đăng nhập |
|---|---|
| Quản trị viên | `admin` / `admin123` |
| Quản lý khoa Công xa | `THP07` — mật khẩu đặt lại ở phần 3 |
| Thí sinh | `dd.nguyenquang`, `DDD01` — mật khẩu đặt lại ở phần 3 |

**Bỏ qua:** tính năng *Quên mật khẩu* — chưa cấu hình SMTP nên không gửi được mail. Chỉ nói một câu là hệ thống có luồng OTP qua email.

---

## B. Trình tự quay

### 1. Mở đầu *(1 phút)*
Tên đề tài, GVHD, sinh viên. Một câu về bài toán: bệnh viện vẫn thi giấy, chấm bằng bảng tính, khó kiểm soát gian lận, không tra cứu lại được.
Nói công nghệ: **.NET 8 + React 19 + SQL Server, thời gian thực bằng SignalR**.

### 2. Đăng nhập & phân quyền *(1 phút)*
- Đăng nhập `admin` → vào thẳng `/admin/dashboard`.
- Gõ tay URL `/dept-manager/dashboard` → **bị đá sang trang Unauthorized**.
> *"Phân quyền không chỉ là ẩn menu — gõ thẳng URL vẫn bị chặn ở tầng route."*

### 3. Khoa/phòng và người dùng *(3 phút)*
| Bước | Thao tác |
|---|---|
| a | **Khoa/Phòng ban** → *Nhập từ Excel* → `05_khoaphong_moi.xlsx` → **Xác nhận** → 3 đơn vị mới |
| b | Nhập lại chính file đó → báo **"đã tồn tại — bỏ qua"**, không tạo trùng |
| c | **Người dùng** → *Nhập từ Excel* → `04_nguoidung_moi.xlsx` → **5 thành công · 1 thất bại** |
| d | Đặt lại mật khẩu `THP07`, `dd.nguyenquang`, `DDD01` thành `123456` |

**Câu quan trọng nhất của cả video nằm ở bước c:**
> *"Dòng CX106 có vai trò Quản lý khoa nhưng bỏ trống cột Khoa/Phòng nên bị từ chối. Trước khi sửa, dòng như vậy tạo ra một tài khoản quản lý khoa không gắn khoa nào, mà cả hệ thống hiểu 'không gắn khoa' là 'không giới hạn' — tài khoản đó xem được dữ liệu của mọi khoa."*

### 4. Ngân hàng câu hỏi *(3 phút)*
| Bước | Thao tác | Kết quả |
|---|---|---|
| a | Lọc khoa **Công xa**, lọc theo thể loại và độ khó | 43 câu |
| b | Thêm tay 1 câu trắc nghiệm | |
| c | *Nhập từ Excel* · Khoa **Công xa** · **Trắc nghiệm** · `01_...xlsx` → **Bắt đầu import** | 10 câu |
| d | *Nhập từ Excel* · **Tự luận** · `02_...xlsx` → **Xem trước & Sửa** → **Xác nhận Import 4 câu** | 4 câu |
| e | *Nhập từ Word* · **Trắc nghiệm** · `03_...docx` → **Bắt đầu nhập** | 5/5 câu |
| f | Lọc lại Công xa | 43 → **62 câu** |

Ở bước **d** dừng lại cho người xem thấy bảng xem trước có ô **Đáp án mẫu** sửa được.
Ở bước **e** mở file Word ra cho thấy **đáp án đúng chính là chữ in đậm**.
> *"Import luôn qua bước xem trước và kiểm tra trùng lặp, không ghi thẳng vào cơ sở dữ liệu."*

### 5. Tạo kỳ thi & sinh đề *(2,5 phút)*
**Kỳ thi → Tạo kỳ thi:**

| Trường | Giá trị |
|---|---|
| Tên | `Demo bảo vệ đồ án - Khoa Công xa` |
| Khoa | Công xa |
| Bắt đầu / Kết thúc | hôm nay (lùi 10 phút) / sau 1 tháng |
| Thời lượng · Tổng câu | 10 phút · 5 câu |
| Số câu đúng tối thiểu | **để trống** — dùng ở phần 9 |

Lưu xong đổi trạng thái sang **Đang diễn ra**.

**Bấm vào tên kỳ thi** → *Ai được thi* → *Sinh đề ngẫu nhiên*:

> **2 đề · 5 câu · Trắc nghiệm 4 · Tự luận 1 · Dễ 2 · Trung bình 2 · Khó 1**

Xem trước từng đề → **hai đề có câu hỏi khác nhau**.
> *"Hệ thống kiểm tra ngân hàng có đủ câu để hai đề không trùng nhau; không đủ thì từ chối và nói rõ thiếu bao nhiêu câu loại gì."*

### 6. Đăng ký dự thi *(1 phút)*
- Cửa sổ ẩn danh → `/dang-ky` → điền họ tên, CCCD, điện thoại, email, mật khẩu, khoa muốn thi → **Gửi**.
- Cửa sổ Admin → **Duyệt đăng ký** → bấm **Duyệt**.
> *"Người ngoài bệnh viện tự đăng ký dự thi, lấy số CCCD làm tên đăng nhập. Đăng ký vào trạng thái chờ, quản trị viên duyệt thì tài khoản mới dùng được."*

### 7. Thi trực tuyến & chống gian lận *(4 phút)* — **phần quan trọng nhất**
Chia đôi màn hình: **trái = Admin**, **phải = Thí sinh**.

| Bước | Thao tác |
|---|---|
| a | Thí sinh `dd.nguyenquang` đăng nhập → **Phòng chờ thi** → **Vào thi** → bật toàn màn hình |
| b | Trả lời vài câu → **F5** → đáp án vẫn còn |
| c | Gây vi phạm: chuột phải → Ctrl+C → F12 → Esc thoát toàn màn hình → Alt+Tab |
| d | Admin: **Kỳ thi** → nút xanh **Giám sát thi** → số liệu nhảy ngay khi bên kia vi phạm |
| e | Thí sinh **Nộp bài** → hộp xác nhận liệt kê câu chưa trả lời → xem kết quả |

> *"Hệ thống theo dõi bảy hành vi: chuyển tab, mất tiêu điểm cửa sổ, chuột phải, sao chép, F12, tải lại trang, thoát toàn màn hình. Mỗi lần ghi vào cơ sở dữ liệu và đẩy ngay về trang giám sát. Quá 6 lần là kết thúc bài thi."*
> *"Đáp án được lưu tạm liên tục — mất mạng hay sập máy giữa giờ thi, vào lại không mất bài."*

**Lưu ý:** vi phạm **4–5 lần rồi dừng** để còn nộp được bài. Muốn quay cảnh bị đuổi thi thì dùng thí sinh thứ hai `DDD01`.

### 8. Chấm điểm & AI *(2,5 phút)*
- **Chấm điểm** → chọn kỳ thi → bảng kết quả, xem chi tiết một bài.
- **Chấm tự luận hàng loạt** (`/admin/grading/bulk`):
  - Tab **AI gợi ý, tôi duyệt lại** → **AI Chấm** → hiện **🤖 AI gợi ý** kèm lý giải, **điểm chưa chốt**.
  - Bấm vào điểm AI gợi ý → điểm được chốt.
  - Tab **AI tự chốt điểm** → chấm câu khác → vào thẳng.

> *"AI đối chiếu bài làm với đáp án gợi ý đã khai ở ngân hàng câu hỏi rồi đề xuất điểm kèm lý giải. Em để mặc định là chế độ có người duyệt, vì điểm thi liên quan tới xếp loại nhân viên — không nên để mô hình ngôn ngữ quyết định một mình."*

> AI không phản hồi = hết quota ngày. Dừng quay, hôm sau quay lại cảnh này.

### 9. Công bố điểm & kết quả *(2 phút)*
| Bước | Thao tác | Kết quả |
|---|---|---|
| a | **Kết quả thi** → chọn kỳ thi demo | mọi bài hiện **"— Chưa xác định"** |
| b | **Kỳ thi** → Sửa → *Số câu đúng tối thiểu* = **3** → Lưu | |
| c | Quay lại **Kết quả thi**, làm mới | hiện **Đạt / Không đạt** |
| d | **Chấm điểm** → **Công bố điểm (tất cả)** | |
| e | Cửa sổ thí sinh tải lại | giờ mới thấy điểm |
| f | **Xuất file Excel** → mở file ra | cột *Tổng điểm* và *Kết quả* |

> *"Chưa khai ngưỡng đạt thì hệ thống trả **Chưa xác định** chứ không mặc định là Đạt — nếu mặc định Đạt thì bài sai hết vẫn báo đạt. Đây từng là một lỗi logic và em đã sửa."*
> *"Điểm không tự hiện cho thí sinh, phải được công bố."*

### 10. Thống kê & Audit log *(1 phút)*
- **Thống kê**: chỉ số theo khoa và theo kỳ thi.
- **Audit Log**: bấm một dòng → chi tiết có *Trạng thái · Method & Endpoint · IP*.
> *"Mọi thao tác làm thay đổi dữ liệu đều ghi vết: ai, lúc nào, từ IP nào. Các lượt chỉ đọc thì không ghi, để log khỏi loãng."*

### 11. Phân quyền theo khoa *(1,5 phút)* — **phần ăn điểm**
Đăng xuất → đăng nhập `THP07` / `123456`:

| Chỗ xem | Quản lý khoa thấy | Toàn hệ thống có |
|---|---|---|
| Người dùng | 3 người của Công xa | 41 người |
| Ngân hàng câu hỏi | chỉ câu của Công xa | 243 câu |
| Menu | 10 mục | 12 mục (thiếu Khoa/Phòng ban, Loại câu hỏi) |

> *"Chặn ở tầng server chứ không phải chỉ lọc giao diện. Em đã rà soát và vá mười vị trí mà trước đây một tài khoản quản lý khoa chưa được gán khoa sẽ đọc được toàn bộ người dùng và cả ngân hàng câu hỏi kèm đáp án của mọi khoa. Em dựng lại bản cũ để đo và xác nhận lỗ hổng đã bị bịt."*

### 12. Kiểm thử *(1 phút)*
```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\backend_bantayvang; dotnet test BanTayVang.API.Tests\BanTayVang.API.Tests.csproj
```
```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\bantayvang-fe; npx playwright test
```
> *"Kiểm thử đơn vị 11/11 đạt. Kiểm thử giao diện đầu-cuối 22 kịch bản trong 12 tệp, chạy thật trên trình duyệt. Hiện 21/22 — ca còn lại là chấm AI, phụ thuộc quota miễn phí 20 lượt mỗi ngày của Gemini, không phải lỗi logic."*

### 13. Kết luận *(1 phút)*
Đã số hóa trọn vòng đời một kỳ kiểm tra nội bộ: ngân hàng câu hỏi → sinh đề không trùng → thi có chống gian lận và giám sát thời gian thực → chấm tự động và chấm AI có người duyệt → công bố điểm, xuất báo cáo, truy vết.
Hướng phát triển: đánh giá định lượng độ chính xác chấm AI, báo cáo so sánh giữa các khoa, triển khai production, ứng dụng di động cho thí sinh.

---

## C. Nếu chỉ còn 10 phút

Giữ: **2 · 4 · 5 · 7 · 8 · 9 · 11 · 12**. Bỏ: 3, 6, 10 và phần thêm tay ở mục 4.
