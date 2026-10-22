@echo off
if "%~1"=="" goto doctor
wsl.exe --distribution Ubuntu-24.04 --cd /home/ddd/src/Pharos --exec bash /mnt/g/AI4Math/Pharos-local/control.sh %*
exit /b %ERRORLEVEL%
:doctor
wsl.exe --distribution Ubuntu-24.04 --cd /home/ddd/src/Pharos --exec bash /mnt/g/AI4Math/Pharos-local/control.sh doctor
exit /b %ERRORLEVEL%
