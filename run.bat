@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  echo First run: setting up. This can take a few minutes.
  py -3 -m venv .venv || python -m venv .venv || goto fail
)
.venv\Scripts\python.exe -m pip install -q -r requirements.txt || goto fail
.venv\Scripts\python.exe -m streamlit run app.py
goto end
:fail
echo.
echo Setup failed. Install Python 3.10 or newer from python.org and check your internet, then try again.
:end
pause
