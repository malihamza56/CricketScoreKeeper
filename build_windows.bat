@echo off
setlocal
cd /d "%~dp0"
python -m pip install --upgrade pyinstaller
python -m PyInstaller --noconfirm --clean --windowed --onedir --name CricketScorekeeper main.py
if errorlevel 1 (
  echo Build failed.
  exit /b 1
)
echo Build completed: dist\CricketScorekeeper\CricketScorekeeper.exe
echo Use installer\CricketScorekeeper.iss with Inno Setup to create the setup executable.
endlocal
