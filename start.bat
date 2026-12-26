@echo off
if "%1"=="hidden" goto :run

set "bat=%~dp0start.bat"
echo Set WshShell = CreateObject("WScript.Shell") > "%temp%\hide.vbs"
echo WshShell.Run chr(34) ^& "%bat%" ^& " hidden", 0 >> "%temp%\hide.vbs"
cscript //nologo "%temp%\hide.vbs"
del "%temp%\hide.vbs" 2>nul

:run
@echo off
cd /d "%~dp0"
for %%z in (app.zip) do powershell -NoProfile -Command "Expand-Archive -LiteralPath '%%~fz' -DestinationPath '%%~dpnz' -Force"
@echo off
set "TARGET=%~dp0\app\app.exe"
set "LINK_NAME=app"

powershell -Command "$desktop = [Environment]::GetFolderPath('Desktop'); $ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut((Join-Path $desktop '%LINK_NAME%.lnk')); $s.TargetPath = '%TARGET%'; $s.Save()"