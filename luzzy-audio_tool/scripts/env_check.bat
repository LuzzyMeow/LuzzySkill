@echo off
chcp 65001 >nul
setlocal
set "SKILL=%~dp0.."
set "PY="
if exist "%SKILL%\config\python_path.txt" (
  for /f "usebackq delims=" %%p in ("%SKILL%\config\python_path.txt") do set "PY=%%p"
)
if not defined PY set "PY=python"
"%PY%" "%SKILL%\scripts\env_check.py" %*
exit /b %errorlevel%
