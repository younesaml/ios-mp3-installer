@echo off
rem Double-click this file to start iOS MP3 Installer on Windows.
rem Keep the window open while you download. Close it (or press Ctrl+C) to stop.

title iOS MP3 Installer
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "%~dp0"

curl -s -m 2 http://localhost:8790/ >nul 2>&1
if %errorlevel%==0 (
  echo iOS MP3 Installer is already running in another window.
  echo You can close this one.
  pause
  exit /b
)

where py >nul 2>&1
if %errorlevel%==0 (
  py server.py
) else (
  python server.py
)

echo.
echo iOS MP3 Installer stopped.
pause
