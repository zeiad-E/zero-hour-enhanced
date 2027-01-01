@echo off
rem Builds Zero Hour (Release) from ..\..\GeneralsGameCode without the MFC tools.
call "C:\Program Files (x86)\Microsoft Visual Studio\18\BuildTools\VC\Auxiliary\Build\vcvarsall.bat" x86 -vcvars_ver=14.44 || exit /b 10
set "INCLUDE=%INCLUDE%;%~dp0include"
cd /d "%~dp0..\..\GeneralsGameCode" || exit /b 11
cmake --preset win32 -DRTS_BUILD_GENERALS=OFF -DRTS_BUILD_ZEROHOUR=ON -DRTS_BUILD_CORE_TOOLS=OFF -DRTS_BUILD_ZEROHOUR_TOOLS=OFF || exit /b 12
cmake --build build/win32 --config Release --target z_generals -j 6 || exit /b 13
dir "build\win32\GeneralsMD\Release\generalszh.exe" || exit /b 14
