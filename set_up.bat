@echo off
chcp 65001 >nul
echo ========================================
echo Game Button Auto Clicker - Setup
echo ========================================
echo.
echo Creating isolated conda environment...
echo.

REM Create conda environment
echo [1/3] Creating conda environment 'game_clicker'...
echo This may take a few minutes...
echo.
conda create -n game_clicker python=3.11 -y
if errorlevel 1 (
    echo.
    echo [WARNING] Environment may already exist or creation failed
    echo Continuing with existing environment...
    echo.
)

REM Activate environment
echo [2/3] Activating conda environment...
call conda activate game_clicker
if errorlevel 1 (
    echo [ERROR] Failed to activate conda environment
    pause
    exit /b 1
)
echo [OK] Environment activated
echo.

REM Install dependencies
echo [3/3] Installing Python dependencies...
echo This may take a few minutes...
echo.
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo [ERROR] Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo Conda environment 'game_clicker' has been created and configured.
echo.
echo Next steps:
echo 1. Take screenshots of the game buttons
echo 2. Save them as button_1.png, button_2.png, and button_3.png in the images/ folder
echo 3. Run run.bat to start the auto clicker
echo.
echo Note: The environment will be automatically activated when you run run.bat
echo.
pause
