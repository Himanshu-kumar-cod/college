# Demand Forecasting for Retail Inventory Optimization

## Project Overview
Retail businesses struggle with overstocking and understocking due to inaccurate demand estimation. Inefficient forecasting leads to increased operational costs and lost sales opportunities. 

This project solves this by implementing a **time-series forecasting + inventory policy workflow** that turns demand predictions into reorder decisions. It helps retail teams plan stock with data-driven safety stock and reorder points.

## Features
- **Data Generation**: Produces a synthetic historical retail sales dataset encompassing real-world trends like weekly and yearly seasonality.
- **Time-Series Forecasting**: Utilizes an Exponential Smoothing (Holt-Winters) statistical model to predict future demand.
- **Performance Evaluation**: Provides metrics such as Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE).
- **Inventory Optimization**: Calculates safety stock, reorder point, and recommended order quantity using lead-time demand and target service level.
- **Visualization**: Generates performance graphs mapping historical facts, actual held-out data, validation forecasts, and future forecast windows.
- **Interactive Dashboard**: Streamlit app with user-controlled lead time, service level, review period, and current inventory.

## Project Structure
- `data_generator.py`: Generates the initial dataset (`retail_sales.csv`).
- `forecasting_model.py`: Forecasting engine + inventory policy calculator.
- `main.py`: CLI entry point to run complete pipeline and print optimization recommendations.
- `app.py`: Streamlit interface for interactive forecasting and inventory decisions.
- `run.bat`: Windows quick launcher for Streamlit.
- `requirements.txt`: The Python libraries required to run this project.

## How to Run (CLI)

1. **Install Python Dependencies**
   Open terminal and install required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run End-to-End Pipeline**
   ```bash
   python main.py
   ```

3. **View the Results**
   - Console output includes MAE, RMSE, safety stock, reorder point, and recommended order quantity.
   - A graph image named `forecast_results.png` is generated in the project folder.

## How to Run (Web App)

```bash
python -m streamlit run app.py
```

Or on Windows, double-click `run.bat`.

## Forecast-to-Inventory Logic

The project converts forecasted demand into inventory recommendations using:

- **Safety Stock** = `z * sigma_demand * sqrt(lead_time)`
- **Reorder Point** = `(avg_daily_demand * lead_time) + safety_stock`
- **Recommended Order Quantity** = demand over `(lead_time + review_period)` plus safety stock

These values are displayed in both CLI and Streamlit output to support practical retail replenishment decisions.
