@echo off
setlocal
cd /d "%~dp0"

set "VENV_PY=%~dp0.venv\Scripts\python.exe"

if not exist "%VENV_PY%" (
    where python >nul 2>nul
    if errorlevel 1 (
        echo Python 3.8 or newer was not found.
        echo Install Python from https://www.python.org/downloads/windows/
        echo During setup, enable "Add python.exe to PATH", then run this file again.
        goto failed
    )

    python --version
    if errorlevel 1 (
        echo Python was found but could not be started.
        echo Reinstall Python 3.8 or newer and enable "Add python.exe to PATH".
        goto failed
    )

    python -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>nul
    if errorlevel 1 (
        echo Python 3.8 or newer is required. Install a supported version and run this file again.
        goto failed
    )

    echo Creating the project-local virtual environment...
    python -m venv ".venv"
    if errorlevel 1 (
        echo Could not create .venv. Check that Python includes the venv and Tcl/Tk components.
        goto failed
    )
)

"%VENV_PY%" -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>nul
if errorlevel 1 (
    echo The existing .venv is not usable with Python 3.8 or newer.
    echo Delete the .venv folder in this project, then run this file again.
    goto failed
)

echo Checking project-local dependencies...
"%VENV_PY%" -m pip install -r "requirements.txt"
if errorlevel 1 (
    echo Dependency installation failed. Check your internet connection and try again.
    goto failed
)

echo Starting Files Combiner...
"%VENV_PY%" "file_combiner.py"
if errorlevel 1 (
    echo Files Combiner exited with an error.
    goto failed
)

exit /b 0

:failed
echo.
pause
exit /b 1
