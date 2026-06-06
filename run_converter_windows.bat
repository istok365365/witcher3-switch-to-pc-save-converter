@echo off
setlocal

cd /d "%~dp0"

echo Witcher 3 Switch to PC Save Converter
echo =====================================
echo.

if not exist "input" mkdir "input"
if not exist "output" mkdir "output"

dir /b "input\*.sav" >nul 2>nul
if errorlevel 1 (
    echo No .sav files were found in the input folder.
    echo.
    echo Put your JKSV-exported Witcher 3 files into:
    echo %cd%\input
    echo.
    echo Then double-click this file again.
    echo.
    pause
    exit /b 1
)

set "PYTHON_CMD="

py -3 --version >nul 2>nul
if not errorlevel 1 set "PYTHON_CMD=py -3"

if not defined PYTHON_CMD (
    python --version >nul 2>nul
    if not errorlevel 1 set "PYTHON_CMD=python"
)

if not defined PYTHON_CMD (
    echo Python 3 was not found.
    echo.
    echo Install Python 3 from https://www.python.org/downloads/
    echo During installation, enable "Add python.exe to PATH".
    echo.
    pause
    exit /b 1
)

%PYTHON_CMD% convert_witcher3_switch_to_pc.py
set "EXIT_CODE=%ERRORLEVEL%"

echo.
if "%EXIT_CODE%"=="0" (
    echo Done. Converted files are in:
    echo %cd%\output
) else (
    echo Conversion failed. Read the messages above for details.
)
echo.
pause
exit /b %EXIT_CODE%
