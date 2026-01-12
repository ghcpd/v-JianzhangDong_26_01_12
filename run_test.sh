#!/bin/bash

# Test script for Linux/macOS

echo "Running tests..."

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

#!/bin/bash

# Test script for Linux/macOS

echo "Running tests..."

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run the unit tests
python -m unittest tests.py

# Check exit code
if [ $? -eq 0 ]; then
    echo "Tests passed."
    exit 0
else
    echo "Tests failed."
    exit 1
fi

# Check exit code
if [ $? -eq 0 ]; then
    echo "Tests passed."
    exit 0
else
    echo "Tests failed."
    exit 1
fi