@echo off
rem Local LLM for Sovereign Glance (game profile: base_url http://127.0.0.1:8080/v1,
rem model qwen4-35b-a3b-gsq-rco-iq3_xxs, openai format, no API key).
rem Model + engine are NOT copied here: this .bat launches the install in
rem C:\Code\Ai_Model (same config as its start-qwen4-35b-a3b-SC117-Strata-029-131k.bat).
title Qwen4-35B-A3B SC117 ablit - Strata 0.2.29 131K - Sovereign Glance LLM
echo =====================================================
echo  MODEL   : SC117 Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS
echo  ENGINE  : Strata 0.1.77 (0.2.29 package), prebuilt CUDA 13
echo  MTP     : new 2026-12-07 weights (IQ4_NL), spec 3
echo  SPEED   : chat 60.2 / agent 74.7 t/s, prefill 1,687 / 2,551
echo  CONTEXT : 131,072 tokens, int8 KV, xhigh thinking
echo  API     : http://127.0.0.1:8080/v1  (model id: qwen4-35b-a3b-gsq-rco-iq3_xxs)
echo  GAME    : run start-server.bat in the repo root
echo =====================================================
if not exist "C:\Code\Ai_Model\Strata-PR8514\terminal\.venv\Scripts\python.exe" (
  echo Strata install not found: C:\Code\Ai_Model\Strata-PR8514\terminal
  pause
  exit /b 1
)
cd /d "C:\Code\Ai_Model\Strata-PR8514\terminal"
".venv\Scripts\python.exe" "serve\server.py" --engine strata --config "C:\Code\Ai_Model\Strata-029\strata-qwen4-sc117-131k-029.json" --port 8080
pause
