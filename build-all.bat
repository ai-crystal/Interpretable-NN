@echo off
setlocal
if exist "%SystemRoot%\System32\chcp.com" "%SystemRoot%\System32\chcp.com" 65001 >nul
cd /d "%~dp0"
for %%B in (v1-seeing-the-black-box v2-features-circuits v3-geometry-of-representation v4-limits-of-explanation) do (
  call "%~dp0build-%%B.bat" --batch
  if errorlevel 1 (
    echo [ERROR] build failed: %%B
    pause
    exit /b 1
  )
)
echo All books built.
pause
