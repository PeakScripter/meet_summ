@echo off
echo 🎤 PyAudio Installation - Alternative Methods
echo ============================================
echo.

echo Method 1: Trying pre-compiled wheel from different sources...
echo.

REM Try different wheel URLs for different Python versions
set PYTHON_VERSION=%PYTHON_VERSION%
if not defined PYTHON_VERSION (
    for /f "tokens=2" %%i in ('python -c "import sys; print(f'cp{sys.version_info.major}{sys.version_info.minor}')"') do set PYTHON_VERSION=%%i
)

echo Python version detected: %PYTHON_VERSION%

REM Try multiple wheel sources
echo Trying wheel from lfd.uci.edu...
pip install https://download.lfd.uci.edu/pythonlibs/archived/pyaudio-0.2.11-%PYTHON_VERSION%-%PYTHON_VERSION%-win_amd64.whl
if %errorlevel% equ 0 (
    echo ✅ PyAudio installed successfully!
    goto :success
)

echo Trying wheel from files.pythonhosted.org...
pip install https://files.pythonhosted.org/packages/ab/42/b4f04721c5c5bfc196ce156b3c768998ef8c0ae3654ed29ea5020c749a6b/PyAudio-0.2.11-cp311-cp311-win_amd64.whl
if %errorlevel% equ 0 (
    echo ✅ PyAudio installed successfully!
    goto :success
)

echo.
echo Method 2: Using conda (if available)...
conda --version >nul 2>&1
if %errorlevel% equ 0 (
    echo Conda found, trying conda install...
    conda install -c conda-forge pyaudio -y
    if %errorlevel% equ 0 (
        echo ✅ PyAudio installed via conda!
        goto :success
    )
) else (
    echo Conda not found, skipping...
)

echo.
echo Method 3: Installing from source with build tools...
echo This requires Visual Studio Build Tools to be installed.
echo.

REM Check if Visual Studio Build Tools are available
where cl >nul 2>&1
if %errorlevel% equ 0 (
    echo Visual Studio Build Tools found, trying to install from source...
    pip install pyaudio
    if %errorlevel% equ 0 (
        echo ✅ PyAudio installed from source!
        goto :success
    )
) else (
    echo Visual Studio Build Tools not found.
    echo Please install Microsoft C++ Build Tools from:
    echo https://visualstudio.microsoft.com/visual-cpp-build-tools/
)

echo.
echo Method 4: Using alternative audio library...
echo Installing sounddevice as PyAudio alternative...
pip install sounddevice
if %errorlevel% equ 0 (
    echo ✅ sounddevice installed as PyAudio alternative!
    echo Note: You may need to update the code to use sounddevice instead of pyaudio.
)

echo.
echo ❌ All PyAudio installation methods failed.
echo.
echo Manual installation options:
echo 1. Install Microsoft Visual C++ Build Tools
echo    Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
echo    Then run: pip install pyaudio
echo.
echo 2. Use Anaconda/Miniconda
echo    conda install pyaudio
echo.
echo 3. The application will work without PyAudio for file-based processing
echo.
goto :end

:success
echo.
echo 🎉 PyAudio installation completed successfully!
echo You can now use real-time audio recording features.

:end
pause
