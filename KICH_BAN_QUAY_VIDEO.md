# Kịch bản quay video demo — Hệ thống Kiểm tra nội bộ "Bàn Tay Vàng"

Tổng thời lượng mục tiêu: **26–28 phút**. 28 cảnh, chia 7 chương (Phụ lục B có bản rút gọn 12 phút).
Mọi tên nút, nhãn menu, URL trong kịch bản này đều lấy từ code thật, không phỏng đoán.

---

## PHẦN 0 — CHUẨN BỊ (làm hết trước khi bấm ghi)

### 0.1. Bốn việc bắt buộc

| # | Việc | Lệnh / cách làm |
|---|---|---|
| 1 | Chạy backend | `dotnet run --launch-profile http` trong `backend_bantayvang/BanTayVang.API` → http://localhost:5293 |
| 2 | Chạy frontend | `npm run dev` trong `bantayvang-fe` → http://localhost:3000 |
| 3 | Reset mật khẩu 3 tài khoản demo (xem 0.3) | Qua UI Admin, chính nó là một cảnh demo |
| 4 | Mở sẵn thư mục `demo_import` (xem 0.4) | 5 file nhập liệu đã test sẵn, dùng ngay khi quay |

```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\backend_bantayvang\BanTayVang.API; dotnet run --launch-profile http
```

```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\bantayvang-fe; npm run dev
```

### 0.2. Ba cảnh báo thật, đã kiểm chứng — đọc trước khi lên lịch quay

**(a) Chống gian lận sẽ bắt chính anh.**
Màn hình làm bài lắng nghe `visibilitychange`, `window.blur`, chuột phải, Ctrl+C, Ctrl+Shift+I/J, F12, Ctrl+R và việc thoát toàn màn hình. **Alt-Tab sang cửa sổ OBS trong lúc đang thi = một lần cảnh báo gian lận.** Quá 6 lần là bài thi bị kết thúc cưỡng chế.
→ Bật ghi **trước** khi vào bài thi, đừng chạm vào cửa sổ ghi nữa, và tận dụng chính cơ chế này làm Cảnh 16.

**(b) Quota Gemini chỉ 20 lượt/ngày (gói miễn phí, model `gemini-3.6-flash`).**

> **Cập nhật 30/11:** quota của ngày 29/11 đã hết sạch vì ba lượt chạy kiểm thử, và đã
> được cấp lại từ khoảng 07:00 ngày 30/11. Hôm nay **chưa gọi AI lần nào**, còn nguyên
> 20 lượt. Giữ nguyên nguyên tắc: **đừng chạy `npx playwright test` trước khi quay xong
> Chương 5** — một lượt chạy bộ e2e ăn mất vài lượt gọi AI.

Hết quota thì API trả 429 và tính năng chấm AI không phản hồi được. → **Quay Chương 5 (chấm AI) trước**, và chỉ chạy bộ e2e **sau khi đã quay xong**, vì e2e cũng gọi AI thật.
Kiểm tra quota còn hay hết ngay trước khi quay bằng cách bấm "AI Chấm" một lần cho 1 câu: ra gợi ý là còn, báo lỗi là hết — chờ sang ngày hôm sau.

**(c) Tính năng "Quên mật khẩu" sẽ KHÔNG gửi được email.**
`appsettings.json` hiện đặt `SmtpUsername` = `DAN_GMAIL_CUA_BAN_VAO_DAY@gmail.com` trong khi `EnableEmailSending: true`. Gmail từ chối xác thực.
Mã OTP lưu trong bảng `EmailVerificationCodes` nhưng dưới dạng **băm BCrypt** (`$2a$10$…`, 60 ký tự), nên **không thể tra mã từ database** để lách.
→ Chọn một trong hai:
- **Quay đủ**: điền Gmail thật + App Password 16 ký tự vào `EmailSettings` trước khi ghi.
- **Bỏ qua**: cắt Cảnh 24, chỉ nói "hệ thống có luồng đặt lại mật khẩu qua OTP email, trong bản demo cục bộ chưa cấu hình SMTP".

### 0.3. Tài khoản demo

| Vai | Username | Ghi chú |
|---|---|---|
| Admin | `admin` / `admin123` | Có sẵn, dùng được ngay |
| Quản lý khoa | `THP07` — Phạm Lâm Lạc Thư, quản lý khoa **Công xa** | **Mật khẩu không biết** → phải reset ở Cảnh 6 |
| Thí sinh 1 | `dd.nguyenquang` — Nguyễn Quang G, khoa Công xa | Reset mật khẩu ở Cảnh 6 |
| Thí sinh 2 | `DDD01` — Vo Huy, khoa Công xa | Reset mật khẩu ở Cảnh 6 |

Đặt mật khẩu demo thống nhất là `123456` (quy tắc hiện hạ xuống 6 ký tự cho môi trường demo).

### 0.4. Bộ file nhập liệu `demo_import` — đã test sẵn

Thư mục **`demo_import/`** cạnh mã nguồn có 5 file, nội dung hoàn toàn mới, **đã nhập thử thành công qua đúng giao diện sẽ bấm trên camera** rồi xoá sạch khỏi cơ sở dữ liệu. Chi tiết từng file xem `demo_import/README.txt`.

| File | Dùng ở | Kết quả đã kiểm chứng |
|---|---|---|
| `01_cauhoi_tracnghiem_Congxa.xlsx` | Ngân hàng câu hỏi → Nhập từ Excel | Thành công **10** câu |
| `02_cauhoi_tuluan_Congxa.xlsx` | Ngân hàng câu hỏi → Nhập từ Excel (Tự luận) | Thành công **4** câu, qua bước xem trước |
| `03_cauhoi_tracnghiem_Congxa.docx` | Ngân hàng câu hỏi → Nhập từ Word | Thành công **5/5** câu |
| `04_nguoidung_moi.xlsx` | Người dùng → Nhập từ Excel | **5 thành công · 1 thất bại** (cố ý) |
| `05_khoaphong_moi.xlsx` | Khoa/Phòng ban → Nhập từ Excel | 3 tên mới, không trùng khoa nào |

**Vì sao file 02 (tự luận) là bắt buộc:** ngân hàng khoa **Công xa** có 43 câu nhưng **toàn bộ là Trắc nghiệm, 0 câu Tự luận**. Không có câu tự luận thì không sinh được đề có tự luận, và không có gì để demo chấm AI. Nhập file 02 xong thì Công xa có 2 câu tự luận mức Dễ, 1 Trung bình, 1 Khó.

Khi đó cấu hình sinh đề dưới đây chắc chắn hợp lệ (đã tính theo đúng thuật toán kiểm tra phân bổ của `ExamCampaignService`; bộ đếm trắc nghiệm của Công xa là Dễ 15 · Trung bình 21 · Khó 7):

> **2 đề · 5 câu mỗi đề · Trắc nghiệm 4 · Tự luận 1 · Dễ 2 · Trung bình 2 · Khó 1**

Đừng xin số câu tự luận vượt quá số câu đang có ở mỗi mức độ khó — hệ thống sẽ từ chối và báo "Thiếu … câu hỏi Tự luận để 2 đề không trùng nhau". (Nếu muốn, cứ để nó báo lỗi một lần trên camera rồi sửa — đó là bằng chứng tốt cho phần kiểm tra ràng buộc.)

### 0.5. Dựng hai cửa sổ trình duyệt

Token JWT nằm trong `localStorage` theo origin, nên **hai vai không thể cùng một cửa sổ**:
- **Cửa sổ A** (Chrome thường): Admin / Quản lý khoa.
- **Cửa sổ B** (Chrome ẩn danh hoặc Edge): Thí sinh.

Cảnh 17 (giám sát thời gian thực) cần **chia đôi màn hình**: A bên trái là trang giám sát, B bên phải là thí sinh đang thi.

### 0.6. Trạng thái dữ liệu hiện tại (để không nói sai số trên camera)

Số liệu đúng tại thời điểm 30/11, sau khi đã thử xong bộ file nhập liệu và dọn sạch:

41 người dùng · 243 câu hỏi · 62 khoa/phòng (60 đang hoạt động, 2 đơn vị ngưng hoạt động từ trước) · 9 kỳ thi · 28 đề thi · 34 bài làm · 35 cảnh báo gian lận.
Không có bài thi nào đang làm, không có đăng ký nào đang chờ duyệt → **đăng ký chờ duyệt phải tạo trực tiếp trên camera** ở Cảnh 12.

### 0.7. Điều KHÔNG nên mở trên camera

- `/admin/exams` — route còn tồn tại trong `router.tsx` nhưng **không có trong menu** và không chỗ nào trong app trỏ tới. Danh sách đề thi được xem bên trong trang chi tiết kỳ thi. Vào bằng URL tay sẽ khiến người xem thắc mắc.
- Swagger `http://localhost:5293/swagger` — chỉ mở nếu anh chủ động muốn giới thiệu API; nó bày ra toàn bộ endpoint, dễ bị hỏi lan.

---

## CHƯƠNG 1 — MỞ ĐẦU & PHÂN QUYỀN (≈3 phút)

### Cảnh 1 — Giới thiệu (0:00–0:50)
**Màn hình:** slide tên đề tài, hoặc trang `/login`.
**Lời thoại:**
> "Em xin trình bày đồ án *Hệ thống Kiểm tra nội bộ Bàn Tay Vàng*, xây dựng cho Bệnh viện Nhi Đồng 2. Hệ thống số hóa toàn bộ quy trình kiểm tra tay nghề nội bộ: quản lý ngân hàng câu hỏi, sinh đề ngẫu nhiên, thi trực tuyến có chống gian lận, chấm điểm tự động và chấm tự luận bằng AI, cho đến thống kê và truy vết.
> Backend .NET 8 với Entity Framework Core và SQL Server. Frontend React 19 với Redux Toolkit và TailwindCSS. Giao tiếp thời gian thực qua SignalR."

### Cảnh 2 — Bốn vai và hai lớp phân quyền (0:50–1:40)
**Màn hình:** sơ đồ phân quyền (chuẩn bị sẵn 1 slide).
**Lời thoại:**
> "Hệ thống có bốn vai: Quản trị viên, Quản lý khoa, Nhân viên nội bộ, và Thí sinh ngoài. Phân quyền hai lớp: lớp thứ nhất chặn theo vai, lớp thứ hai chặn theo phạm vi khoa — một quản lý khoa chỉ thấy đúng dữ liệu khoa mình. Em sẽ chứng minh cả hai lớp ở cuối video."

### Cảnh 3 — Đăng nhập Admin (1:40–2:20)
**Thao tác:** `/login` → `admin` / `admin123` → vào `/admin/dashboard`.
**Chỉ ra:** điều hướng tự động theo vai; 12 mục menu bên trái.
**Lời thoại:**
> "Sau khi đăng nhập, hệ thống đọc vai trong token và tự điều hướng về khu vực tương ứng. Menu bên trái chỉ hiện những mục mà vai này được phép."

### Cảnh 4 — Chặn truy cập trái phép (2:20–2:50)
**Thao tác:** gõ thẳng `http://localhost:3000/dept-manager/dashboard` vào thanh địa chỉ (đang là Admin).
**Kết quả mong đợi:** bị đẩy sang `/unauthorized`.
**Lời thoại:**
> "Phân quyền không chỉ ở việc ẩn menu. Gõ thẳng URL của khu vực khác vẫn bị chặn ở tầng route."

---

## CHƯƠNG 2 — QUẢN TRỊ DỮ LIỆU NỀN (≈5 phút)

### Cảnh 5 — Tổng quan hệ thống (2:50–3:30)
**Thao tác:** menu **Tổng quan**.
**Chỉ ra:** thẻ *Điểm trung bình* (toàn hệ thống), *Đang diễn ra* (bài thi đang làm), *Hoàn thành* (bài đã nộp); danh sách hoạt động gần đây.
**Lời thoại:**
> "Trang tổng quan gom các chỉ số toàn hệ thống trong một lượt truy vấn duy nhất — trước đây phần này gọi nhiều truy vấn rời, em đã gộp lại để giảm tải cho SQL Server."

### Cảnh 6 — Quản lý người dùng + Reset mật khẩu (3:30–5:10)
**Thao tác:**
1. Menu **Người dùng** → giới thiệu bảng, bộ lọc theo khoa / theo vai / tìm kiếm.
2. **Thêm người dùng** → điền một nhân viên mới (mã NV, họ tên, email, khoa, vai) → Lưu.
3. Sửa người dùng đó → đổi chức danh → Lưu.
4. **Nhập từ Excel** → chọn `demo_import/04_nguoidung_moi.xlsx` → **Nhập tài khoản**.
   Kết quả: **5 thành công · 1 thất bại**, kèm đúng dòng lỗi:
   *"Dòng 7: Mã nhân viên 'CX106' có vai trò Quản lý khoa nhưng thiếu cột Khoa/Phòng - bắt buộc phải có khoa quản lý"*
5. Bấm biểu tượng **"Đặt lại mật khẩu"** trên dòng `THP07` → đặt `123456`.
6. Làm tiếp cho `dd.nguyenquang` và `DDD01`.
7. Minh hoạ khóa/mở tài khoản (đổi Trạng thái).

**Lời thoại:**
> "Ngoài tạo tay, hệ thống nhận cả file Excel để tạo hàng loạt. Em cố ý để một dòng sai trong file: tài khoản CX106 có vai trò Quản lý khoa nhưng bỏ trống cột Khoa/Phòng — hệ thống từ chối đúng dòng đó và vẫn tạo 5 dòng còn lại.
> Đây không phải lỗi bịa ra cho vui: trước khi sửa, dòng như vậy tạo được một tài khoản quản lý khoa không gắn khoa nào, và mọi nơi trong hệ thống hiểu 'không gắn khoa' là 'không giới hạn', nên tài khoản đó xem được dữ liệu của tất cả các khoa.
> Mật khẩu được băm bằng BCrypt, nên ngay cả quản trị viên cũng không đọc được mật khẩu cũ — chỉ có thể đặt lại. Em đang đặt lại ba tài khoản để dùng cho phần demo thi sau."

> Đây chính là bước chuẩn bị 0.3 — làm luôn trên camera thì vừa demo tính năng vừa khỏi mất công làm trước.

### Cảnh 7 — Khoa / Phòng ban (5:10–5:40)
**Thao tác:**
1. Menu **Khoa/Phòng ban** → chỉ danh mục khoa phòng theo cơ cấu thật của bệnh viện.
2. Thêm một đơn vị mới bằng tay → vô hiệu hóa nó.
3. **Nhập từ Excel** → chọn `demo_import/05_khoaphong_moi.xlsx` → **Xác nhận** → 3 đơn vị mới được tạo.
4. *(tuỳ chọn, đáng quay)* Nhập lại chính file đó lần hai → hệ thống báo **"đã tồn tại — bỏ qua"** cả 3 dòng, không tạo trùng.

**Lời thoại:**
> "Danh mục khoa phòng lấy theo cơ cấu thật của bệnh viện. Đây là dữ liệu nền, mọi câu hỏi, kỳ thi và người dùng đều gắn vào một đơn vị. Nhập hàng loạt bằng Excel, và nếu nhập trùng thì hệ thống bỏ qua chứ không tạo bản sao."

### Cảnh 8 — Ngân hàng câu hỏi (5:40–8:00) ★ cảnh dài, nhiều tính năng
**Thao tác:**
1. Menu **Ngân hàng câu hỏi** → lọc khoa = **Công xa** → thấy 43 câu.
2. Lọc theo **Thể loại** (Trắc nghiệm / Tự luận) và **Độ khó**.
3. **Thêm câu hỏi** kiểu **Trắc nghiệm**: nội dung + 4 đáp án, tick đáp án đúng, chọn độ khó, khoa Công xa.
4. Sửa một câu, đính kèm **ảnh** minh họa.
5. **Nhập từ Excel — Trắc nghiệm**: chọn Khoa **Công xa**, Loại **Trắc nghiệm**, file `demo_import/01_cauhoi_tracnghiem_Congxa.xlsx` → **Bắt đầu import** → *Import thành công 10 câu hỏi*.
6. **Nhập từ Excel — Tự luận**: chọn Khoa **Công xa**, Loại **Tự luận**, file `demo_import/02_cauhoi_tuluan_Congxa.xlsx` → **Xem trước & Sửa** → dừng lại cho người xem thấy bảng xem trước có ô **Đáp án mẫu** sửa được → **✓ Xác nhận Import 4 câu**.
7. **Nhập từ Word**: chọn Khoa **Công xa**, Hình thức **Trắc nghiệm**, file `demo_import/03_cauhoi_tracnghiem_Congxa.docx` → **Bắt đầu nhập** → *Import thành công 5/5 câu hỏi từ Word*.
   Mở file Word đó ra cho hội đồng thấy **đáp án đúng chính là chữ in đậm**.
8. Lọc lại khoa Công xa → số câu đã tăng từ 43 lên **62**.
9. Nhắc tính năng **kiểm tra câu hỏi trùng** khi nhập: nhập lại cùng file sẽ báo từng dòng "đã tồn tại trong CSDL".

**Lời thoại:**
> "Ngân hàng câu hỏi là trái tim của hệ thống. Mỗi câu gắn ba thuộc tính quyết định việc sinh đề: khoa, thể loại, độ khó.
> Với câu tự luận có thêm ô *Đáp án gợi ý* — đây là căn cứ để AI đối chiếu khi chấm, không phải để hiển thị cho thí sinh.
> Nhập liệu hàng loạt hỗ trợ cả Excel và Word, vì ngân hàng câu hỏi của bệnh viện đang nằm rải rác ở hai định dạng này. Import luôn qua một bước xem trước và kiểm tra trùng lặp — không ghi thẳng vào cơ sở dữ liệu."

### Cảnh 9 — Loại câu hỏi (8:00–8:20)
**Thao tác:** menu **Loại câu hỏi** → hai loại TN / TL.
**Lời thoại:**
> "Hai thể loại được quản lý thành danh mục riêng để sau này mở rộng thêm dạng câu hỏi mới mà không phải sửa code."

---

## CHƯƠNG 3 — VÒNG ĐỜI MỘT KỲ THI (≈4 phút)

### Cảnh 10 — Tạo kỳ thi (8:20–9:40)
**Thao tác:** menu **Kỳ thi** → **Tạo kỳ thi**. Điền:

| Trường | Giá trị dùng cho demo |
|---|---|
| Tên kỳ thi | `Demo bảo vệ đồ án - Khoa Công xa` |
| Khoa/Phòng | **Công xa** |
| Thời gian bắt đầu | hôm nay, **trước giờ hiện tại ~10 phút** |
| Thời gian kết thúc | sau 1 tháng |
| Thời lượng làm bài | `10` phút (để timer chạy thấy rõ trên video) |
| Tổng số câu | `5` |
| Số câu đúng tối thiểu để Đạt | **để TRỐNG** (cố ý — sẽ dùng ở Cảnh 21) |
| Chế độ truy cập | Theo khoa |
| Chế độ luyện tập | tắt |

Sau khi lưu: đổi **Trạng thái** của kỳ thi sang **Đang diễn ra**.

**Lời thoại:**
> "Một kỳ thi khai báo phạm vi khoa, khung thời gian mở, thời lượng làm bài và ngưỡng đạt. Em cố ý để trống ngưỡng đạt — cuối video em sẽ cho thấy hệ thống xử lý trường hợp này thế nào.
> Chế độ truy cập có hai kiểu: *Theo khoa* — mọi người của khoa đều thi được; và *Danh sách chỉ định* — chỉ những thí sinh được phân công."

### Cảnh 11 — Sinh đề ngẫu nhiên + Ai được thi (9:40–11:20)
**Thao tác:**
1. Bấm vào tên kỳ thi → vào trang chi tiết, thấy khu **📋 Danh sách đề thi** với 4 nút: *Làm mới · Ai được thi · Sinh đề ngẫu nhiên · Tạo đề thủ công*.
2. **Ai được thi** → hộp thoại liệt kê 3 nhân viên khoa Công xa.
3. *(tuỳ chọn, rất đáng quay)* **Sinh đề ngẫu nhiên** với cấu hình sai trước: 2 đề × 5 câu, Tự luận **2** → hệ thống báo thiếu câu tự luận. Rồi sửa lại cho đúng.
4. **Sinh đề ngẫu nhiên** với cấu hình đúng: **Số đề 2 · Tổng câu 5 · Khoa nguồn Công xa · Trắc nghiệm 4 · Tự luận 1 · Dễ 2 · Trung bình 2 · Khó 1** → Tạo.
5. Hai đề xuất hiện. Bấm **Xem trước đề thi** trên từng đề → chỉ ra **hai đề có câu hỏi khác nhau**.
6. Chỉ các nút còn lại trên dòng đề: *Thống kê*, *Phân công thí sinh*, *Chỉnh sửa*, *Xóa*, cột *Công bố điểm*.

**Lời thoại:**
> "Bộ sinh đề nhận vào một ma trận: bao nhiêu trắc nghiệm, bao nhiêu tự luận, phân bổ theo ba mức độ khó. Hệ thống kiểm tra ngân hàng có đủ câu để sinh ra số đề yêu cầu mà **không đề nào trùng đề nào** — nếu không đủ nó từ chối và nói rõ thiếu bao nhiêu câu loại gì, như vừa thấy.
> Hai đề vừa sinh có bộ câu hỏi khác nhau hoàn toàn. Đây là biện pháp chống gian lận ở tầng dữ liệu: hai thí sinh ngồi cạnh nhau không làm cùng một đề."

### Cảnh 12 — Đăng ký dự thi công khai & Duyệt (11:20–12:20)
**Thao tác:**
1. **Cửa sổ B**: mở `http://localhost:3000/dang-ky` → điền *Họ và tên · Số CCCD · Số điện thoại · Email · Mật khẩu · Khoa muốn thi* → Gửi.
2. **Cửa sổ A**: menu **Duyệt đăng ký** → thấy đăng ký vừa gửi → bấm **Duyệt**.

**Lời thoại:**
> "Người chưa có tài khoản thì tự đăng ký dự thi ở trang công khai này, lấy **số CCCD làm tên đăng nhập**. Đăng ký xong nằm ở trạng thái chờ, quản trị viên vào duyệt thì tài khoản mới dùng được."

> Giữ cảnh này đơn giản: đăng ký bình thường rồi admin duyệt, không cần giải thích thêm về phân loại thí sinh hay mục đích dự thi.

---

## CHƯƠNG 4 — THI TRỰC TUYẾN & CHỐNG GIAN LẬN (≈5 phút) ★ phần quan trọng nhất

> **Bật ghi toàn màn hình trước Cảnh 13 và không chạm vào cửa sổ ghi cho tới hết Cảnh 18.**
> Chia màn hình: Cửa sổ A (Admin, trang giám sát) bên trái · Cửa sổ B (Thí sinh) bên phải.

### Cảnh 13 — Phòng chờ thi (12:20–12:50)
**Thao tác:** Cửa sổ B → `/login` → `dd.nguyenquang` / `123456` → vào **Phòng chờ thi**.
**Chỉ ra:** kỳ thi *Demo bảo vệ đồ án* hiện ra kèm thời lượng và số câu; các kỳ chưa tới giờ hiện nhãn *Chờ thi*.
**Lời thoại:**
> "Thí sinh đăng nhập vào phòng chờ. Hệ thống tự lọc ra những kỳ thi mà người này đủ điều kiện: đúng khoa, đang trong khung thời gian mở, và chưa làm."

### Cảnh 14 — Vào bài thi (12:50–13:40)
**Thao tác:** bấm vào kỳ thi → **Bắt đầu thi** → trang `/exam/:id` mở **toàn màn hình**.
**Chỉ ra:**
- Đồng hồ đếm ngược.
- Bảng điều hướng câu hỏi với trạng thái từng câu (đã trả lời / chưa).
- Câu trắc nghiệm chọn đáp án; câu tự luận ô nhập văn bản.
- Trả lời 3 câu rồi **tải lại trang** → câu trả lời vẫn còn.

**Lời thoại:**
> "Giao diện làm bài chạy toàn màn hình, không có menu, không có đường thoát. Câu trả lời được lưu tạm liên tục về server — em tải lại trang, các đáp án vẫn nguyên. Mất mạng hay sập máy giữa giờ thi thì thí sinh vào lại không mất bài."

### Cảnh 15 — Chống gian lận (13:40–15:10) ★
**Thao tác — làm lần lượt, dừng 2 giây sau mỗi lần để người xem đọc được cảnh báo:**
1. Bấm **chuột phải** → cảnh báo lần 1.
2. **Ctrl+C** → lần 2.
3. **F12** → lần 3.
4. **Esc** để thoát toàn màn hình → lần 4.
5. **Alt+Tab** sang cửa sổ khác rồi quay lại → lần 5.
6. Lặp thêm 2 lần bất kỳ → vượt 6 → **bài thi bị kết thúc cưỡng chế**, màn hình khoá.

**Chỉ ra:** đồng hồ góc hiển thị `n/6 lần vi phạm`; mỗi lần vi phạm bật thông báo vàng giữa màn hình.

**Lời thoại:**
> "Hệ thống theo dõi bảy hành vi: chuyển tab, mất tiêu điểm cửa sổ, chuột phải, sao chép, mở công cụ nhà phát triển bằng F12 hoặc Ctrl+Shift+I, tải lại trang, và thoát toàn màn hình.
> Mỗi lần vi phạm được ghi vào cơ sở dữ liệu kèm thời điểm và loại hành vi, đồng thời đẩy tức thì về trang giám sát của giám thị. Ngưỡng là 6 lần — lần thứ 7 bài thi bị kết thúc cưỡng chế và tính điểm trên phần đã làm."

> **Lưu ý khi dựng:** nếu muốn giữ bài thi để nộp bình thường ở Cảnh 18, hãy vi phạm **đúng 4–5 lần rồi dừng**, và quay riêng cảnh "bị kết thúc cưỡng chế" bằng thí sinh thứ hai (`DDD01`). Nếu dùng chung một thí sinh thì bài đã bị khoá, không nộp được nữa.

### Cảnh 16 — Giám sát thời gian thực (15:10–16:10) ★
**Thao tác:**
1. Cửa sổ B: cho `DDD01` vào thi (bài thứ hai, để có người đang thi).
2. Cửa sổ A: menu **Kỳ thi** → trên dòng kỳ thi demo bấm nút xanh **Giám sát thi** → `/admin/ky-thi/:id/monitor`.
3. Để hai cửa sổ cạnh nhau. Bên B gây một vi phạm → bên A **số liệu nhảy ngay, không cần tải lại**.

**Chỉ ra:** *Tổng thí sinh đang thi* · *Có cảnh báo vi phạm* · danh sách thí sinh và tiến độ.
**Lời thoại:**
> "Trang *Giám sát kỳ thi thời gian thực* dùng SignalR. Giám thị thấy ai đang thi, làm tới câu mấy, ai vừa vi phạm — ngay khi việc đó xảy ra, không cần bấm làm mới. Nút giám sát chỉ xuất hiện với kỳ thi đang chuẩn bị hoặc đang diễn ra."

### Cảnh 17 — Nộp bài & xem kết quả (16:10–17:00)
**Thao tác:** Cửa sổ B → **Nộp bài** → hộp xác nhận liệt kê **các câu chưa trả lời** → xác nhận → trang `/exam-result/:id`.
**Chỉ ra:** điểm phần trắc nghiệm có ngay; phần tự luận ghi *chờ chấm*.
**Lời thoại:**
> "Trước khi nộp, hệ thống liệt kê những câu còn bỏ trống để thí sinh không nộp thiếu do vô ý. Nộp xong, phần trắc nghiệm được chấm tự động tức thì. Phần tự luận chuyển sang hàng đợi chờ chấm."

---

## CHƯƠNG 5 — CHẤM ĐIỂM & AI (≈4 phút)

> Chương này gọi Gemini thật. **Quay chương này sớm trong ngày**, trước khi quota 20 lượt/ngày bị tiêu hết.

### Cảnh 18 — Chấm điểm & chấm tự luận thủ công (17:00–18:00)
**Thao tác:** Cửa sổ A → menu **Chấm điểm** → chọn kỳ thi demo → bảng kết quả.
**Chỉ ra:** cột số câu đúng, tổng điểm, trạng thái công bố; nút **Xem chi tiết** từng bài → xem từng câu trả lời.
Vào **Chấm tự luận** → nhập điểm tay cho câu tự luận của một bài.
**Lời thoại:**
> "Trắc nghiệm máy chấm. Tự luận thì có hai đường: người chấm tự nhập điểm như em vừa làm, hoặc nhờ AI."

### Cảnh 19 — Chấm tự luận bằng AI, hai chế độ (18:00–20:00) ★
**Thao tác:**
1. Vào trang **Chấm tự luận hàng loạt** (`/admin/grading/bulk`).
2. Chỉ ra hai tab: **AI tự chốt điểm** và **AI gợi ý, tôi duyệt lại**.
3. Chọn tab **AI gợi ý, tôi duyệt lại** → bấm **AI Chấm (n câu)** → chờ vài giây → xuất hiện dòng **🤖 AI gợi ý:** kèm điểm và lý giải, **nhưng điểm chưa được chốt**.
4. Bấm vào nút điểm mà AI gợi ý để **duyệt** → điểm được chốt.
5. Chuyển sang tab **AI tự chốt điểm** → chấm một câu khác → điểm vào thẳng, không cần duyệt.

**Lời thoại:**
> "Hệ thống dùng Gemini để đối chiếu câu trả lời của thí sinh với *đáp án gợi ý* đã khai ở ngân hàng câu hỏi, rồi đề xuất điểm kèm lý giải.
> Có hai chế độ, và sự khác nhau giữa chúng là chủ ý thiết kế. Chế độ *AI gợi ý, tôi duyệt lại*: AI chấm xong **không** ghi điểm, chỉ đưa gợi ý, người chấm phải bấm xác nhận. Chế độ *AI tự chốt điểm*: dùng cho khối lượng lớn, AI ghi điểm luôn.
> Em để mặc định là chế độ có người duyệt, vì điểm thi liên quan tới xếp loại nhân viên — không nên để mô hình ngôn ngữ quyết định một mình."

> **Nếu AI không phản hồi trên camera:** gần như chắc chắn là hết quota ngày (429). Dừng ghi, không giải thích lòng vòng, quay lại cảnh này ngày mai.

---

## CHƯƠNG 6 — CÔNG BỐ, KẾT QUẢ, THỐNG KÊ (≈4 phút)

### Cảnh 20 — Công bố điểm & trạng thái "Chưa xác định" (20:00–21:30) ★
**Thao tác:**
1. Menu **Kết quả thi** → chọn kỳ thi demo.
2. Chỉ cột kết quả: vì kỳ thi **chưa khai ngưỡng đạt**, mọi bài hiện **"— Chưa xác định"**.
3. Về menu **Kỳ thi** → **Sửa kỳ thi** → đặt *Số câu đúng tối thiểu để Đạt* = **3** → Lưu.
4. Trở lại **Kết quả thi** → làm mới → giờ hiện **Đạt** / **Không đạt** đúng theo ngưỡng.
5. Về **Chấm điểm** → bấm **Công bố điểm (tất cả)**, và minh hoạ công bố lẻ cho một thí sinh.
6. Cửa sổ B: thí sinh tải lại trang kết quả → **giờ mới thấy điểm**.

**Lời thoại:**
> "Khi kỳ thi chưa khai ngưỡng đạt, hệ thống trả về **Chưa xác định** chứ không mặc định là Đạt — vì nếu mặc định Đạt thì một bài làm sai hết vẫn báo đạt, điều này từng là một lỗi logic và em đã sửa.
> Điểm cũng không tự hiện cho thí sinh. Phải được công bố — lẻ từng người hoặc cả kỳ. Trước khi công bố, thí sinh chỉ thấy *chưa có kết quả*. Hệ thống còn có tác vụ nền tự công bố các kỳ thi đã hết hạn."

### Cảnh 21 — Xuất kết quả ra Excel (21:30–22:20)
**Thao tác:** trang **Kết quả thi** → **Xuất file Excel** → mở file vừa tải.
**Chỉ ra:** các cột *Số câu đúng · Tổng số câu · **Tổng điểm** · Kết quả*; dòng chưa có ngưỡng ghi **Chưa xác định**.
**Lời thoại:**
> "Kết quả xuất ra Excel để phòng Tổ chức lưu hồ sơ. Cột *Tổng điểm* ghi đúng điểm quy đổi, và cột *Kết quả* phản ánh cả ba trạng thái Đạt, Không đạt, Chưa xác định."

### Cảnh 22 — Thống kê (22:20–23:00)
**Thao tác:** menu **Thống kê**.
**Chỉ ra:** các chỉ số người dùng, câu hỏi, bài thi, điểm, cảnh báo vi phạm; biểu đồ phân bố.
**Lời thoại:**
> "Trang thống kê tổng hợp theo khoa và theo kỳ thi, phục vụ báo cáo định kỳ cho ban giám đốc."

### Cảnh 23 — Audit Log (23:00–23:50)
**Thao tác:** menu **Audit Log** → chỉ ra ba thẻ *Lượt tương tác · Lỗi/Cảnh báo · Lượt đăng nhập* → bộ **Lọc nhanh** → bấm một dòng để mở **Chi tiết Sự kiện**.
**Chỉ ra:** trong chi tiết có *Trạng thái · Method & Endpoint · IP Address*.
**Lời thoại:**
> "Mọi hành động làm thay đổi dữ liệu đều được ghi vết: ai, lúc nào, từ IP nào, gọi endpoint gì, kết quả ra sao. Các lượt chỉ đọc thì không ghi — em đã lọc bỏ để log không bị loãng và để giảm ghi đĩa."

### Cảnh 24 — Thông báo thời gian thực (23:50–24:20)
**Thao tác:** menu **Thông báo** → chỉ danh sách. Nếu còn thời gian: để hai cửa sổ cạnh nhau, tạo một sự kiện ở A và cho chuông ở B nhảy số.
**Lời thoại:**
> "Thông báo cũng chạy qua SignalR — thí sinh biết ngay khi điểm được công bố hoặc khi có kỳ thi mới, không phải tải lại trang."

### Cảnh 25 — Đổi mật khẩu / Quên mật khẩu (24:20–24:50)
**Thao tác:** Cửa sổ B → menu thí sinh → **Đổi mật khẩu** → đổi thành công.
*(Chỉ quay tiếp phần dưới nếu đã cấu hình SMTP thật — xem mục 0.2c)*
`/quen-mat-khau` → nhập email → nhận mã OTP trong hộp thư → nhập mã → đặt mật khẩu mới.
**Lời thoại (nếu không có SMTP):**
> "Hệ thống có luồng đặt lại mật khẩu qua mã OTP gửi về email, mã được băm trước khi lưu và có thời hạn. Trong bản demo cục bộ này em chưa cấu hình máy chủ gửi mail nên xin phép không trình diễn trực tiếp."

---

## CHƯƠNG 7 — BẢO MẬT & KIỂM THỬ (≈3 phút) ★ phần ăn điểm

### Cảnh 26 — Phân quyền theo phạm vi khoa (24:50–26:00) ★
**Thao tác:**
1. Đăng xuất Admin. Đăng nhập `THP07` / `123456` → vào `/dept-manager/dashboard`.
2. Menu **Người dùng** → **chỉ thấy 3 người của khoa Công xa**, không phải 41 người toàn hệ thống.
3. Menu **Ngân hàng câu hỏi** → **chỉ thấy câu hỏi khoa Công xa**, không phải cả 243 câu.
4. Thử tạo một câu hỏi và chọn khoa khác → hệ thống ghim về khoa của chính mình / từ chối.
5. So sánh menu: quản lý khoa có 10 mục, không có *Khoa/Phòng ban* và *Loại câu hỏi*.

**Lời thoại:**
> "Đây là lớp phân quyền thứ hai. Tài khoản này quản lý khoa Công xa. Danh sách người dùng chỉ ra ba người của khoa, trong khi hệ thống có 41 người. Ngân hàng câu hỏi chỉ ra các câu của khoa, trong khi tổng là 243 câu.
> Việc chặn này làm ở **tầng server**, không phải chỉ lọc ở giao diện. Em đã rà soát và vá mười vị trí mà trước đây một tài khoản quản lý khoa chưa được gán khoa sẽ bị hệ thống hiểu là *không giới hạn* — và khi đó đọc được toàn bộ người dùng cùng toàn bộ ngân hàng câu hỏi kèm đáp án của mọi khoa. Em đã dựng lại bản cũ để đo và xác nhận lỗ hổng này đã bị bịt."

### Cảnh 27 — Kiểm thử (26:00–27:00)
**Thao tác:** terminal.
```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\backend_bantayvang; dotnet test BanTayVang.API.Tests\BanTayVang.API.Tests.csproj
```
```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\bantayvang-fe; npx playwright test
```
**Lời thoại:**
> "Hệ thống có hai lớp kiểm thử. Kiểm thử đơn vị cho phần nghiệp vụ dễ sai: xác thực ràng buộc kỳ thi, nhập danh mục khoa. Và **22 kịch bản kiểm thử giao diện đầu-cuối bằng Playwright trong 12 tệp**, chạy thật trên trình duyệt: đăng nhập, phân quyền, chống gian lận, lưu tạm bài làm, nhập Excel, công bố điểm.
> Hiện 21 trên 22 kịch bản đạt. Kịch bản còn lại là ca chấm AI — nó phụ thuộc quota miễn phí 20 lượt mỗi ngày của Gemini, hết quota thì ca đó đỏ, không phải lỗi logic."

> **Đừng chạy `npx playwright test` trước khi quay xong Chương 5** — bộ test gọi Gemini thật và sẽ ăn hết quota ngày. Bộ test tự dọn dữ liệu nó tạo ra (chỉ xóa đúng kỳ thi và đề thi của chính nó), nên không ảnh hưởng dữ liệu demo.

### Cảnh 28 — Kết luận (27:00–27:40)
**Lời thoại:**
> "Tổng kết: hệ thống đã số hóa trọn vòng đời một kỳ kiểm tra nội bộ — từ ngân hàng câu hỏi, sinh đề ngẫu nhiên không trùng, thi trực tuyến có chống gian lận và giám sát thời gian thực, chấm tự động và chấm tự luận bằng AI có người duyệt, đến công bố điểm, xuất báo cáo và truy vết toàn bộ hành động.
> Hướng phát triển tiếp: phân trang phía server cho các bảng dữ liệu lớn, và đưa hàng đợi chấm AI ra khỏi bộ nhớ tiến trình để không mất việc khi khởi động lại.
> Em xin hết. Cảm ơn thầy cô đã lắng nghe."

---

## PHỤ LỤC A — Checklist bấm ghi

- [ ] Backend chạy, swagger trả 200
- [ ] Frontend chạy ở cổng 3000
- [ ] Đã thử bấm "AI Chấm" 1 lần → còn quota Gemini
- [ ] Chưa chạy `npx playwright test` hôm nay
- [ ] 2 cửa sổ trình duyệt riêng biệt (thường + ẩn danh)
- [ ] Đã reset mật khẩu `THP07`, `dd.nguyenquang`, `DDD01` (hoặc để nguyên và quay ở Cảnh 6)
- [ ] Zoom trình duyệt 100%, ẩn thanh bookmark, dọn tab lạ
- [ ] Tắt thông báo Windows (Focus assist), tắt Zalo/Messenger
- [ ] Ghi 1920×1080, 30fps trở lên; thu cả micro
- [ ] Đã quyết định: có cấu hình SMTP để quay Cảnh 25 hay bỏ

## PHỤ LỤC B — Nếu phải cắt ngắn còn 12 phút

Giữ lại: Cảnh 3 (đăng nhập) · 8 (ngân hàng câu hỏi, rút gọn) · 10–11 (tạo kỳ thi + sinh đề) · 13–17 (thi, chống gian lận, giám sát, nộp bài) · 19 (AI hai chế độ) · 20 (công bố + Chưa xác định) · 26 (phân quyền theo khoa) · 27–28 (kiểm thử + kết luận).
Bỏ: Cảnh 2, 4, 5, 7, 9, 12, 18, 21, 22, 23, 24, 25.

## PHỤ LỤC C — Thứ tự quay khác thứ tự trình chiếu

Nên quay theo thứ tự này rồi dựng lại:
1. **Chương 5 (AI)** — quay sớm nhất trong ngày vì quota.
2. **Chương 4 (thi + chống gian lận + giám sát)** — cần dựng 2 cửa sổ, tốn công nhất.
3. Chương 2, 3, 6, 7 — quay lúc nào cũng được.
4. Chương 1 (mở đầu) — quay cuối, khi đã biết video dài bao nhiêu.
