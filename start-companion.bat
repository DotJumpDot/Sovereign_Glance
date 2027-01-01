@echo off
rem Starts the Sovereign Glance companion engine for Expedition's Gate.
rem Headless rule-mode engine on http://127.0.0.1:8765 -- no browser, no Vite,
rem no web\node_modules, no LLM needed (the caller sends test_mode: true to
rem POST /api/v1/command/game/start). Runs from companion-data\ so the
rem cwd-derived data root (settings, saves, logs) never collides with the
rem dev server's data root in src\.
title Sovereign Glance - companion engine (port 8765)
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
  echo Python venv not found at .venv. Run once:
  echo   py -3.11 -m venv .venv
  echo   .venv\Scripts\python.exe -m pip install -r src\requirements.txt pytest-xdist
  pause
  exit /b 1
)

if not exist "companion-data" mkdir "companion-data"

set CWS_NO_BROWSER=1
set CWS_DISABLE_AUTO_SHUTDOWN=1
set SERVER_PORT=8765
set SERVER_HOST=127.0.0.1

echo =====================================================
echo  Sovereign Glance - companion engine (Expedition's Gate)
echo  API    : http://127.0.0.1:8765  (GET /api/health)
echo  Data   : companion-data\  (separate data root, own saves)
echo  Mode   : rule mode - the caller sends test_mode: true to game/start
echo  Stop   : close this window or Ctrl+C
echo =====================================================
cd /d "%~dp0companion-data"
"..\.venv\Scripts\python.exe" "..\src\src\server\main.py"
pause
