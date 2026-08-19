#!/bin/bash

# Exit immediately if any command fails
set -e

echo "🔎 Searching for an existing Python virtual environment..."

VENV_PATH=""

# Search down to 3 levels deep for the hidden pyvenv.cfg signature file
CFG_FILE=$(find . -maxdepth 3 -name "pyvenv.cfg" -print -quit 2>/dev/null)

if [ -n "$CFG_FILE" ]; then
    # Extract the parent folder containing the configuration file
    VENV_PATH=$(dirname "$CFG_FILE")
    echo "✅ Found existing virtual environment folder at: $VENV_PATH"
else
    # Fallback to creating a new standard environment if missing
    echo "❌ No virtual environment found. Creating one at ./.venv..."
    python3 -m venv .venv
    VENV_PATH="./.venv"
fi

echo "🚀 Activating the virtual environment..."
source "$VENV_PATH/bin/activate"

# Optional step: Install your python packages if a lockfile exists
if [ -f "requirements.txt" ]; then
    echo "📦 Found requirements.txt. Synchronizing dependencies..."
    pip install --upgrade pip --quiet
    pip install -r requirements.txt
fi

if [ -f "app.py" ]; then
    echo "⚡ Launching app.py..."
    python3 app.py
else
    echo "🛑 Error: app.py was not found in the root directory!"
    exit 1
fi
