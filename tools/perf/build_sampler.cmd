@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\18\BuildTools\VC\Auxiliary\Build\vcvarsall.bat" x86 -vcvars_ver=14.44 >nul 2>&1
cd /d "%~dp0"
cl /nologo /O2 /Zi /EHsc /std:c++17 sampler.cpp /Fe:sampler.exe /Fo:sampler.obj
del sampler.obj
