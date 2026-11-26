@echo off
setlocal
if exist "%SystemRoot%\System32\chcp.com" "%SystemRoot%\System32\chcp.com" 65001 >nul
cd /d "%~dp0"
set "PYEXE="
for %%P in (
  "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python312\python.exe"
  "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe"
  "C:\Python312\python.exe"
) do (
  if exist %%P if not defined PYEXE set "PYEXE=%%~P"
)
if not defined PYEXE (
  echo [ERROR] Python 3.10+ not found.
  pause
  exit /b 1
)
"%PYEXE%" books\build\render_figures.py
pause
