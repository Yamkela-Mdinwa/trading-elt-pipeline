#!/bin/bash

# Path to the  global virtual environment
VENV_PATH="/home/yamkela/venv"

# Check if virtual environment exists
if [ ! -d "$VENV_PATH" ]; then
    echo "Virtual environment not found at $VENV_PATH"
    exit 1
fi

# Use the virtual environment's Python interpreter
PYTHON="$VENV_PATH/bin/python"

echo "Running ETL pipeline using $PYTHON"

# 1. Extract
echo "Running extract..."
$PYTHON src/extract/extract_from_csv.py

# 2. Transform
echo "Running transform..."
$PYTHON src/transform/build_clean_table.py

# 3. Load
echo "Running load..."
$PYTHON src/load/load_raw.py

# 4. Visualization
echo "Running visualization..."
$PYTHON src/visualize/equity_curve.py

echo "ETL pipeline completed!"

