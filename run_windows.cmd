@echo off
setlocal

REM Run this script from the project folder in Command Prompt.

python --version >nul 2>&1
if errorlevel 1 (
  echo [ERROR] Python is not installed or not on PATH.
  echo Install Python 3.10+ from https://www.python.org/downloads/windows/
  exit /b 1
)

if not exist .venv (
  echo [INFO] Creating virtual environment...
  python -m venv .venv
)

echo [INFO] Activating virtual environment...
call .venv\Scripts\activate

echo [INFO] Installing dependencies (this may take a few minutes)...
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
  echo [ERROR] Dependency install failed.
  exit /b 1
)

echo [INFO] Launching app in your browser...
streamlit run app.py

endlocal
