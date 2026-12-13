@echo off
setlocal

if exist build\dist\hello.exe goto run_built
if exist .venv\Scripts\python.exe goto run_venv

python src\hello.py %*
exit /b %errorlevel%

:run_built
build\dist\hello.exe %*
exit /b %errorlevel%

:run_venv
.venv\Scripts\python.exe src\hello.py %*
exit /b %errorlevel%
