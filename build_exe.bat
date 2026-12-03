@echo off
setlocal
set PYTHON_EXE=.venv\Scripts\python.exe
if not exist "%PYTHON_EXE%" set PYTHON_EXE=python

"%PYTHON_EXE%" -m pip install -r requirements.txt pyinstaller
if errorlevel 1 exit /b 1

"%PYTHON_EXE%" -m PyInstaller --noconfirm --clean civil-engineering-toolbox.spec
if errorlevel 1 exit /b 1

echo.
echo Build complete: dist\CivilEngineeringToolbox.exe
endlocal
