@echo off
setlocal

echo Python:
python --version
if errorlevel 1 exit /b 1
echo OS: %OS%

if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
    if errorlevel 1 exit /b 1
)

call .venv\Scripts\activate.bat
if errorlevel 1 exit /b 1
python -m pip install --upgrade pip
if errorlevel 1 exit /b 1
python -m pip install -r requirements-dev.txt
if errorlevel 1 exit /b 1

if exist build rmdir /s /q build
mkdir build
if errorlevel 1 exit /b 1

python -m pytest --junitxml=build/test-results.xml
if errorlevel 1 exit /b 1
python -m PyInstaller --onefile --name hello --distpath build/dist --workpath build/work --specpath build src/hello.py
if errorlevel 1 exit /b 1

build\dist\hello.exe > build\smoke-test.txt
if errorlevel 1 exit /b 1
findstr /c:"Hello, World!" build\smoke-test.txt >nul
if errorlevel 1 (
    echo Smoke test failed: expected Hello, World!
    exit /b 1
)

echo CI PASSED
echo Executable: build\dist\hello.exe
exit /b 0
