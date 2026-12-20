@echo off
cd /d "%~dp0bantayvang-fe"

if not exist "node_modules" (
  echo [i] Lan dau chay - dang tai thu vien, mat vai phut...
  call npm install
)

echo.
echo ================================================
echo   FRONTEND - He thong Kiem tra noi bo
echo   Giao dien : http://localhost:3000
echo   Dang nhap : admin / admin123
echo ================================================
echo.

call npm run dev

echo.
echo [!] Frontend da dung. Nhan phim bat ky de dong cua so.
pause >nul
