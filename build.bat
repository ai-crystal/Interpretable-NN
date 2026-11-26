@echo off
setlocal
if exist "%SystemRoot%\System32\chcp.com" "%SystemRoot%\System32\chcp.com" 65001 >nul
cd /d "%~dp0"
set "SLUG=%~1"
if not defined SLUG (
  echo Usage: build.bat ^<book-slug^> ^| figures ^| all
  exit /b 2
)
if /i "%SLUG%"=="figures" (
  call build-figures.bat
  exit /b %errorlevel%
)
if /i "%SLUG%"=="all" (
  for %%B in (v1-seeing-the-black-box v2-features-circuits v3-geometry-of-representation v4-limits-of-explanation) do (
    call "%~dp0build-%%B.bat"
    if errorlevel 1 exit /b 1
  )
  exit /b 0
)
call "%~dp0build-%SLUG%.bat"
exit /b %errorlevel%
