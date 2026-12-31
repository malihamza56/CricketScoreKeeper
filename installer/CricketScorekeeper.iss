; Inno Setup script for Cricket League Scorekeeper V3
#define MyAppName "Cricket League Scorekeeper"
#define MyAppVersion "3.0.0"
#define MyAppPublisher "Cricket League Scorekeeper"
#define MyAppExeName "CricketScorekeeper.exe"

[Setup]
AppId={{A8C4F7A1-3D6B-4F2B-9D3C-000000300000}}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\Cricket League Scorekeeper
DefaultGroupName={#MyAppName}
OutputDir=..\installer_output
OutputBaseFilename=CricketScorekeeperSetup_V3
Compression=lzma
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64

[Files]
Source: "..\dist\CricketScorekeeper\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Cricket League Scorekeeper"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\Cricket League Scorekeeper"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch Cricket League Scorekeeper"; Flags: nowait postinstall skipifsilent
