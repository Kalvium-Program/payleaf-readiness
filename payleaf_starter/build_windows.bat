@echo off
setlocal
cd /d "%~dp0"

echo ======================================
echo Building PayLeaf for Windows
echo ======================================

py -3 -m venv .build-venv
if errorlevel 1 goto failed

call .build-venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt pyinstaller

pyinstaller --noconfirm --clean --onefile --console ^
  --name PayLeaf ^
  --add-data "templates;templates" ^
  --add-data "static;static" ^
  launcher.py

if errorlevel 1 goto failed

echo.
echo Build complete.
echo Give students this file:
echo dist\PayLeaf.exe
echo.
pause
exit /b 0

:failed
echo.
echo Build failed. Check the error messages above.
pause
exit /b 1
