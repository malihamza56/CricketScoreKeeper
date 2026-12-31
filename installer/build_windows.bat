@echo off
setlocal
rem Run from the project root, wherever this script was started from
cd /d "%~dp0.."

python --version >nul 2>&1
if errorlevel 1 goto nopython

python -m pip install -r requirements.txt
if errorlevel 1 goto failed
python -m unittest discover -s tests -v
if errorlevel 1 goto failed
python -m compileall -q main.py src tests
if errorlevel 1 goto failed
python -m PyInstaller --noconfirm --clean --windowed --onedir --name CricketScorekeeper --collect-all matplotlib main.py
if errorlevel 1 goto failed

set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" set "ISCC=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" goto noinno
"%ISCC%" installer\CricketScorekeeper.iss
if errorlevel 1 goto failed

echo.
echo DONE: installer_output\CricketScorekeeperSetup.exe
pause
exit /b 0

:nopython
echo Python not found. Install Python 3.11 and tick "Add python.exe to PATH".
pause
exit /b 1

:noinno
echo App built, but Inno Setup 6 was not found. Install it and run this file again.
pause
exit /b 1

:failed
echo BUILD FAILED. Read the error above.
pause
exit /b 1
