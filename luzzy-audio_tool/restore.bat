@echo off
chcp 65001 >nul
setlocal
rem restore.bat - wrapper around scripts\restore_vocal.py
rem Reads the interpreter path from config\python_path.txt (see README).
set "SKILL=%~dp0"
set "PY="
if exist "%SKILL%config\python_path.txt" (
  for /f "usebackq delims=" %%p in ("%SKILL%config\python_path.txt") do set "PY=%%p"
)
if not defined PY set "PY=python"
if not exist "%PY%" (
  echo [error] python not found: %PY%
  echo         edit config\python_path.txt
  exit /b 2
)
"%PY%" "%SKILL%scripts\restore_vocal.py" %*
exit /b %errorlevel%
