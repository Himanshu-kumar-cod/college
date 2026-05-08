#!/bin/bash

echo "=================================================="
echo "Demand Forecasting for Retail Inventory Optimization"
echo "=================================================="
echo

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is not installed or not available in PATH."
  echo "Please install Python 3 and run again."
  read -n 1 -s -r -p "Press any key to exit..."
  echo
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR" || exit 1

echo "Installing required dependencies..."
python3 -m pip install -r requirements.txt
if [ $? -ne 0 ]; then
  echo "Failed to install dependencies."
  read -n 1 -s -r -p "Press any key to exit..."
  echo
  exit 1
fi

echo
echo "Choose run mode:"
echo "[1] CLI pipeline (python3 main.py)"
echo "[2] Streamlit app (python3 -m streamlit run app.py)"
read -p "Enter 1 or 2: " MODE

if [ "$MODE" = "1" ]; then
  echo "Running CLI pipeline..."
  python3 main.py
elif [ "$MODE" = "2" ]; then
  echo "Starting Streamlit app..."
  python3 -m streamlit run app.py
else
  echo "Invalid choice. Please run again and choose 1 or 2."
fi

echo
read -n 1 -s -r -p "Press any key to exit..."
echo
