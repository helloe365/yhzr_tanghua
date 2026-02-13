@echo off
chcp 65001 >nul
echo ========================================
echo Game Button Auto Clicker
echo ========================================
echo.

REM Activate conda environment
echo [SETUP] Activating conda environment 'game_clicker'...
call conda activate game_clicker
if errorlevel 1 (
    echo [ERROR] Failed to activate conda environment 'game_clicker'
    echo Please run set_up.bat first to create the environment
    pause
    exit /b 1
)
echo [OK] Environment activated
echo.

REM Check if dependencies are installed
echo [CHECK] Verifying Python dependencies...
python -c "import cv2, pyautogui, PIL" >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Missing dependencies detected. Installing...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
    echo [OK] Dependencies installed successfully
    echo.
)

REM Run the script
echo [START] Launching auto clicker...
echo.
python run.py %*

echo.
echo ========================================
echo Program terminated
echo ========================================
pause
