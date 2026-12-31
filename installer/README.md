# Windows installer build

The build script is stored in this folder. From the project root, run `installer\build_windows.bat`, or double-click `build_windows.bat` from inside this folder. The script automatically switches to the project root before installing dependencies, running tests and building the PyInstaller application.

Install Inno Setup 6.3 or newer first; the script then compiles `installer/CricketScorekeeper.iss` itself. The generated setup file is written to `installer_output/CricketScorekeeperSetup.exe`.

The source ZIP contains the build recipe, not a prebuilt Windows installer. Build and test the installer on Windows before describing it as verified.
