# Kịch bản video hướng dẫn cài đặt — bản 2 phút

Cài đặt rút còn **3 việc**: nạp file SQL · sửa một dòng trong `appsettings.json` · bấm chạy hai file bat.
Không phải gõ lệnh, không phải chạy migration.

> Toàn bộ đã chạy thử ngày 30/11: file SQL dựng lại được nguyên vẹn 23 bảng + 28 khoá ngoại và số liệu khớp bản gốc; hai file `.bat` chạy lên backend (API trả 62 khoa) và frontend (http://localhost:3000) thành công.

---

## Chuẩn bị trước khi bấm ghi — quan trọng

Ba thứ này chậm, **chạy trước**, đừng để vào video:

```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\bantayvang-fe; npm install
```

```powershell
cd D:\DATT\Case2\bvnd2-bantayvang\backend_bantayvang; dotnet build
```

- Mở sẵn **SSMS** đã đăng nhập.
- Mở sẵn **File Explorer** ở thư mục gốc mã nguồn, phóng to icon cho thấy rõ 2 file `.bat`.
- Đóng hết cửa sổ terminal cũ, kiểm tra cổng 5293 và 3000 đang trống.

---

## Kịch bản quay

### 0:00 – 0:15 · Mở đầu

> *"Video hướng dẫn cài đặt Hệ thống Kiểm tra nội bộ Bàn Tay Vàng. Yêu cầu máy có SQL Server, .NET 8 và Node.js. Cài đặt gồm ba việc: nạp cơ sở dữ liệu, sửa tài khoản SQL, và chạy."*

Chiếu thư mục gốc mã nguồn, trỏ vào `database_bantayvang.sql`, `CHAY_BACKEND.bat`, `CHAY_FRONTEND.bat`.

### 0:15 – 0:50 · Nạp cơ sở dữ liệu

Kéo `database_bantayvang.sql` thả vào **SSMS** → bấm **Execute (F5)**.
Xong bấm **F5** ở Object Explorer → database `HeThongBanTayVang` hiện ra → mở `Tables` cho thấy danh sách bảng → click phải bảng `Users` → *Select Top 1000 Rows* cho thấy có dữ liệu thật.

> *"File SQL này có sẵn cả cấu trúc bảng lẫn dữ liệu mẫu, nạp một lần là xong, không cần chạy migration. Nó tự tạo database tên HeThongBanTayVang nếu máy chưa có."*

### 0:50 – 1:15 · Sửa tài khoản SQL

Mở **`backend_bantayvang\BanTayVang.API\appsettings.json`** → sửa đúng **một dòng**, dòng `DefaultConnection` (dòng 11):

```json
"DefaultConnection": "Server=localhost;Database=HeThongBanTayVang;User Id=sa;Password=MAT_KHAU_CUA_BAN;TrustServerCertificate=True;"
```

> *"Toàn bộ thông tin kết nối cơ sở dữ liệu nằm ở dòng này. Ai dùng đăng nhập Windows thì thay phần User Id và Password bằng Integrated Security bằng True."*

Lưu lại, đóng.

### 1:15 – 1:35 · Chạy backend

Bấm đúp **`CHAY_BACKEND.bat`** → cửa sổ đen hiện bảng thông tin (SQL Server, Database, API) → chờ dòng `Now listening on: http://localhost:5293`.

Mở trình duyệt vào **http://localhost:5293/swagger** → chiếu danh sách API.

> *"Backend chạy ở cổng 5293. Lần khởi động đầu tiên hệ thống tự tạo tài khoản quản trị nếu chưa có."*

### 1:35 – 1:55 · Chạy frontend và đăng nhập

Bấm đúp **`CHAY_FRONTEND.bat`** → mở **http://localhost:3000** → đăng nhập **`admin` / `admin123`** → vào trang Tổng quan có số liệu.

> *"Phía giao diện không phải cấu hình gì cả, bấm chạy là xong."*

### 1:55 – 2:05 · Kết

> *"Vậy là xong: nạp file SQL, sửa tài khoản SQL trong file bat, bấm chạy hai file. Việc đầu tiên nên làm sau khi cài là đổi mật khẩu admin mặc định."*

---

## Phụ lục A — Nếu không muốn dùng file .bat

```powershell
cd backend_bantayvang\BanTayVang.API; Copy-Item appsettings.json.example appsettings.json
```

Sửa `ConnectionStrings:DefaultConnection` và `JwtSettings:SecretKey` (tối thiểu 32 ký tự) trong `appsettings.json`, rồi:

```powershell
cd ..; dotnet run --project BanTayVang.API
```

```powershell
cd ..\bantayvang-fe; npm install; npm run dev
```

## Phụ lục B — Dựng database trống thay vì dùng dữ liệu mẫu

```powershell
dotnet ef database update --project BanTayVang.API --startup-project BanTayVang.API
```

```powershell
sqlcmd -S localhost -U sa -P <mat_khau> -d HeThongBanTayVang -i seed_du_lieu_nen.sql
```

`seed_du_lieu_nen.sql` chỉ có 6 vai trò, 2 loại câu hỏi, 62 khoa — không có tài khoản nào, admin do ứng dụng tự tạo lúc khởi động.

## Phụ lục C — Lỗi thường gặp

| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| `Login failed for user ...` | Sai tài khoản SQL, hoặc SQL Server chưa bật xác thực hỗn hợp | Sửa 4 dòng đầu `CHAY_BACKEND.bat`; bật SQL Server Authentication trong SSMS |
| Cửa sổ bat hiện rồi tắt ngay | Chưa cài .NET 8 SDK | Cài .NET 8 SDK rồi chạy lại |
| `'npm' is not recognized` | Chưa cài Node.js | Cài Node.js 18+ |
| Ứng dụng không khởi động, báo lỗi khoá JWT | `SecretKey` trong `appsettings.json` ngắn hơn 32 ký tự | Đặt chuỗi dài hơn |
| Giao diện trắng, Console báo **CORS** | Frontend chạy ở cổng khác 3000 | Trả về cổng 3000, hoặc thêm cổng mới vào `Cors:AllowedOrigins` |
| Cổng 5293 hoặc 3000 đã bị chiếm | Còn tiến trình cũ chưa tắt | `netstat -ano \| findstr :5293` rồi `taskkill /F /PID <số>` |
| Ô chọn khoa trống, không thêm được câu hỏi | Database dựng trống mà quên nạp dữ liệu nền | Nạp `database_bantayvang.sql`, hoặc `seed_du_lieu_nen.sql` |
| Chấm tự luận bằng AI không phản hồi | Chưa điền `AiGrading:ApiKey`, hoặc hết hạn mức 20 lượt/ngày của gói miễn phí | Điền khoá, hoặc chờ sang ngày hôm sau |
