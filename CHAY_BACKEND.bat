@echo off
cd /d "%~dp0"

rem ============================================================
rem   File nay CHI de bam dup cho tien - khong chua cau hinh gi.
rem   Tai khoan / mat khau SQL sua trong:
rem       backend_bantayvang\BanTayVang.API\appsettings.json
rem       -> muc "ConnectionStrings" -> "DefaultConnection"
rem ============================================================

if not exist "backend_bantayvang\BanTayVang.API\appsettings.json" (
  echo [i] Chua co appsettings.json - dang tao tu file mau...
  copy "backend_bantayvang\BanTayVang.API\appsettings.json.example" "backend_bantayvang\BanTayVang.API\appsettings.json" >nul
  echo.
  echo [!] HAY MO FILE NAY VA SUA TAI KHOAN SQL TRUOC KHI CHAY LAI:
  echo     backend_bantayvang\BanTayVang.API\appsettings.json
  echo.
  pause
  exit /b
)

echo.
echo ================================================
echo   BACKEND - He thong Kiem tra noi bo
echo   Cau hinh : backend_bantayvang\BanTayVang.API\appsettings.json
echo   API      : http://localhost:5293
echo ================================================
echo.

dotnet run --project backend_bantayvang\BanTayVang.API --launch-profile http

echo.
echo [!] Backend da dung. Nhan phim bat ky de dong cua so.
pause >nul
