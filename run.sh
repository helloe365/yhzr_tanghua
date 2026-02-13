#!/bin/bash

echo "========================================"
echo "Game Button Auto Clicker"
echo "========================================"
echo ""

# Activate conda environment
echo "[SETUP] Activating conda environment 'game_clicker'..."
conda activate game_clicker
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate conda environment 'game_clicker'"
    echo "Please run ./set_up.sh first to create the environment"
    exit 1
fi
echo "[OK] Environment activated"
echo ""

# Check if dependencies are installed
echo "[CHECK] Verifying Python dependencies..."
python3 -c "import cv2, pyautogui, PIL" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "[WARNING] Missing dependencies detected. Installing..."
    echo ""
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install dependencies"
        exit 1
    fi
    echo "[OK] Dependencies installed successfully"
    echo ""
fi

# Run the script
echo "[START] Launching auto clicker..."
echo ""
python run.py "$@"

echo ""
echo "========================================"
echo "Program terminated"
echo "========================================"
