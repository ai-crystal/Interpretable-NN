@echo off
setlocal
if exist "%SystemRoot%\System32\chcp.com" "%SystemRoot%\System32\chcp.com" 65001 >nul
cd /d "%~dp0"
for %%B in (01-seeing-the-black-box 02-features-circuits 03-geometry-of-representation 04-limits-of-explanation) do (
  call "%~dp0build-%%B.bat" --batch
  if errorlevel 1 (
    echo [ERROR] build failed: %%B
    pause
    exit /b 1
  )
)
echo All books built.
pause
