#!/bin/bash

# Run ETL pipeline using global virtual environment
VENV_PATH="/home/yamkela/venv"
export PYTHONPATH="$PWD"  # ensures imports from src work

if [ ! -d "$VENV_PATH" ]; then
    echo "Virtual environment not found at $VENV_PATH"
    exit 1
fi

PYTHON="$VENV_PATH/bin/python"

echo "Running ETL pipeline using $PYTHON"

echo "Running extract..."
$PYTHON src/extract/extract_from_csv.py

echo "Running load..."
$PYTHON src/load/load_raw.py

echo "Running transform..."
$PYTHON src/transform/build_clean_table.py

echo "Running visualization..."
$PYTHON src/visualize/equity_curve.py

echo "ETL pipeline completed!"

