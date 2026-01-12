#!/bin/bash
# Test script for Linux/macOS environments

set -e

# Ensure virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    if [ -f "venv/bin/activate" ]; then
        source venv/bin/activate
    elif [ -f ".venv/bin/activate" ]; then
        source .venv/bin/activate
    else
        echo "ERROR: Virtual environment not found. Please run setup.sh first."
        exit 1
    fi
fi

echo "Running tests on Linux/macOS..."
echo "================================"

# Create logs directory if not exists
mkdir -p logs

# Set PYTHONPATH to include current directory
export PYTHONPATH="$(pwd):$PYTHONPATH"

# Check if all modules can be imported
echo ""
echo "Validating imports..."
python -c "from app.user import register_user, login_user; from app.post import create_post, list_posts; from app.storage import save_user, get_posts; print('✓ All imports successful')" 2>&1 | tee -a logs/test_run.log || {
    echo "✗ Import validation failed"
    exit 1
}

# Run main application as integration test
echo ""
echo "Running integration test..."
python -m app.main 2>&1 | tee -a logs/test_run.log

# Capture exit code
TEST_EXIT_CODE=$?

# Final status
if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo ""
    echo "TEST PASSED" | tee -a logs/test_run.log
    exit 0
else
    echo ""
    echo "TEST FAILED" | tee -a logs/test_run.log
    exit 1
fi
