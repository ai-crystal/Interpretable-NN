@echo off
setlocal
if exist "%SystemRoot%\System32\chcp.com" "%SystemRoot%\System32\chcp.com" 65001 >nul
cd /d "%~dp0"
call "%~dp0build_book.bat" 03-geometry-of-representation %1
if /i not "%~1"=="--batch" pause
exit /b %errorlevel%
