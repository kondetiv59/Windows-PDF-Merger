[Setup]
AppName=PDF Merger
AppVersion=1.0
AppPublisher=My PDF Tools
DefaultDirName={autopf}\PDF Merger
DefaultGroupName=PDF Merger
UninstallDisplayIcon={app}\pdf_merger.exe
Compression=lzma2
SolidCompression=yes
OutputDir=.
OutputBaseFilename=PDF_Merger_Setup

[Files]
; Point to your compiled .exe in the dist folder
Source: "dist\pdf_merger.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
; Creates Start Menu and Desktop shortcuts
Name: "{autoprograms}\PDF Merger"; Filename: "{app}\pdf_merger.exe"
Name: "{autodesktop}\PDF Merger"; Filename: "{app}\pdf_merger.exe"

[Run]
; Option to launch the application right after installation finishes
Filename: "{app}\pdf_merger.exe"; Description: "Launch PDF Merger"; Flags: postinstall nowait skipifsilent