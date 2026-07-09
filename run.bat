@echo off
REM Start the PDF -> Markdown web app
cd /d "%~dp0"
".venv\Scripts\python.exe" app.py
