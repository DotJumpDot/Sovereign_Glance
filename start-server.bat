@echo off
rem Starts the Sovereign Glance dev server (FastAPI backend + Vite, port 5173).
rem Start the LLM first in another window:
rem   llm\start-qwen4-35b-a3b-SC117-Strata-029-131k.bat  (http://127.0.0.1:8080/v1)
title Sovereign Glance - dev server (port 5173)
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
  echo Python venv not found at .venv. Run once:
  echo   py -3.11 -m venv .venv
  echo   .venv\Scripts\python.exe -m pip install -r src\requirements.txt pytest-xdist
  pause
  exit /b 1
)

if not exist "src\web\node_modules" (
  echo node_modules missing - running npm ci in src\web ...
  pushd "src\web"
  call npm ci
  if errorlevel 1 (
    echo npm ci failed.
    popd
    pause
    exit /b 1
  )
  popd
)

echo =====================================================
echo  Sovereign Glance - dev mode
echo  Web UI  : http://localhost:5173  (opens in your browser)
echo  Backend : http://localhost:8002  (first free port from 8002)
echo  LLM     : http://127.0.0.1:8080/v1  (start the llm bat first)
echo  Stop    : close this window or Ctrl+C
echo =====================================================
cd /d "%~dp0src"
"..\.venv\Scripts\python.exe" src\server\main.py --dev
pause
