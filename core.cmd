@echo off
setlocal DisableDelayedExpansion
set "CORE_PY=%~dp0.core\runtime\windows-x64\python\python.exe"
if not exist "%CORE_PY%" (
    echo Missing bundled Python. See .core\runtime\README.md 1>&2
    exit /b 2
)
"%CORE_PY%" -I -B "%~dp0.core\scripts\doctor.py" %*
exit /b %errorlevel%
