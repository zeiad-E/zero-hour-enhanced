@echo off
rem Starts the improved Zero Hour with the files of the installed game. Nothing is copied into the game folder.
set "GAME=D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour"
set "PATH=%GAME%;%PATH%"
cd /d "%GAME%"
start "" "%~dp0generalszh-all-armies.exe" -setCwd "%GAME%" -xres 1366 -yres 768 -mod "%~dp0ZHLooks-all-armies.big"
