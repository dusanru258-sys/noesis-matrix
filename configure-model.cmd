@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo First run: python -m venv .venv
  pause
  exit /b 1
)
.venv\Scripts\python.exe scripts\configure_model.py
