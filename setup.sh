#!/bin/bash

# Setup script for Linux/macOS

echo "Setting up the environment..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python3 is not installed. Please install Python3."
    exit 1
fi

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo "Setup complete. Run 'source venv/bin/activate' to activate the environment."