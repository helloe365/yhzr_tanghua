#!/bin/bash

echo "========================================"
echo "Game Button Auto Clicker - Setup"
echo "========================================"
echo ""
echo "Creating isolated conda environment..."
echo ""

# Initialize conda for bash (if needed)
source "$(conda info --base)/etc/profile.d/conda.sh" 2>/dev/null || true

# Create conda environment
echo "[1/3] Creating conda environment 'game_clicker'..."
echo "This may take a few minutes..."
echo ""
conda create -n game_clicker python=3.11 -y
if [ $? -ne 0 ]; then
    echo ""
    echo "[WARNING] Environment may already exist or creation failed"
    echo "Continuing with existing environment..."
    echo ""
fi

# Activate environment
echo "[2/3] Activating conda environment..."
conda activate game_clicker
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate conda environment"
    exit 1
fi
echo "[OK] Environment activated"
echo ""

# Install dependencies
echo "[3/3] Installing Python dependencies..."
echo "This may take a few minutes..."
echo ""
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Failed to install dependencies"
    echo "Please check your internet connection and try again"
    exit 1
fi

echo ""
echo "========================================"
echo "Setup completed successfully!"
echo "========================================"
echo ""
echo "Conda environment 'game_clicker' has been created and configured."
echo ""
echo "Next steps:"
echo "1. Take screenshots of the game buttons"
echo "2. Save them as button_1.png, button_2.png, and button_3.png in the images/ folder"
echo "3. Run ./run.sh to start the auto clicker"
echo "   (You may need to make it executable: chmod +x run.sh)"
echo ""
echo "Note: The environment will be automatically activated when you run run.sh"
echo ""
