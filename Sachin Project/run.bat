@echo off
setlocal
title Demand Forecasting - Run Launcher

echo ==================================================
echo Demand Forecasting for Retail Inventory Optimization
echo ==================================================
echo.

where python >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not added to PATH.
    echo Please install Python and try again.
    pause
    exit /b 1
)

echo Installing required dependencies...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo Choose run mode:
echo [1] CLI pipeline ^(python main.py^)
echo [2] Streamlit app ^(python -m streamlit run app.py^)
set /p MODE=Enter 1 or 2:

if "%MODE%"=="1" (
    echo Running CLI pipeline...
    python main.py
) else if "%MODE%"=="2" (
    echo Starting Streamlit app...
    python -m streamlit run app.py
) else (
    echo Invalid choice. Please run again and choose 1 or 2.
)

echo.
pause
endlocal
