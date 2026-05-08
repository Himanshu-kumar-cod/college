import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from data_generator import generate_retail_data
from forecasting_model import calculate_inventory_policy
import os

st.set_page_config(page_title="Retail Demand Forecasting", layout="wide")

st.title("📊 Demand Forecasting for Retail Inventory Optimization")
st.markdown("""
Retail businesses struggle with overstocking and understocking. This time-series forecasting model analyzes historical sales data, seasonal trends, and external factors to improve inventory planning.
""")

data_file = "retail_sales.csv"

# Sidebar actions
st.sidebar.header("Data Actions")
if st.sidebar.button("Generate/Reset Historical Data"):
    generate_retail_data(data_file)
    st.sidebar.success("Data generated successfully!")

st.sidebar.header("Inventory Settings")
lead_time_days = st.sidebar.slider("Lead Time (days)", min_value=1, max_value=30, value=7)
review_period_days = st.sidebar.slider("Review Period (days)", min_value=1, max_value=30, value=7)
service_level = st.sidebar.slider("Target Service Level", min_value=0.80, max_value=0.99, value=0.95, step=0.01)
current_inventory = st.sidebar.number_input("Current Inventory (units)", min_value=0, value=500, step=10)

SERVICE_LEVEL_TO_Z = {
    0.80: 0.84,
    0.81: 0.88,
    0.82: 0.92,
    0.83: 0.95,
    0.84: 0.99,
    0.85: 1.04,
    0.86: 1.08,
    0.87: 1.13,
    0.88: 1.17,
    0.89: 1.23,
    0.90: 1.28,
    0.91: 1.34,
    0.92: 1.41,
    0.93: 1.48,
    0.94: 1.55,
    0.95: 1.65,
    0.96: 1.75,
    0.97: 1.88,
    0.98: 2.05,
    0.99: 2.33,
}

# Main logic
if os.path.exists(data_file):
    st.header("1. Historical Sales Data")
    df = pd.read_csv(data_file)
    df['Date'] = pd.to_datetime(df['Date'])
    df.set_index('Date', inplace=True)
    
    st.line_chart(df['Sales'])
    
    st.header("2. Time-Series Forecasting Model (Exponential Smoothing)")
    train_size = int(len(df) * 0.8)
    train, test = df.iloc[:train_size], df.iloc[train_size:]
    
    st.write(f"Training on **{len(train)} days** of data. Validating on **{len(test)} days**.")
    
    if st.button("Run Forecasting Model"):
        with st.spinner("Training Holt-Winters Exponential Smoothing model..."):
            model = ExponentialSmoothing(
                train['Sales'], 
                trend='add', 
                seasonal='add', 
                seasonal_periods=7
            )
            fitted_model = model.fit()
            
            predictions = fitted_model.forecast(len(test))
            
            mae = mean_absolute_error(test['Sales'], predictions)
            rmse = np.sqrt(mean_squared_error(test['Sales'], predictions))

            forecast_horizon = lead_time_days + review_period_days
            future_index = pd.date_range(
                start=df.index.max() + pd.Timedelta(days=1),
                periods=forecast_horizon,
                freq='D'
            )
            future_forecast = fitted_model.forecast(forecast_horizon)
            future_forecast.index = future_index

            rounded_service_level = round(service_level, 2)
            service_level_z = SERVICE_LEVEL_TO_Z.get(rounded_service_level, 1.65)
            inventory_policy = calculate_inventory_policy(
                future_forecast,
                lead_time_days=lead_time_days,
                service_level_z=service_level_z,
                review_period_days=review_period_days,
                current_inventory=float(current_inventory),
            )
            
            st.divider()
            
            st.subheader("Model Evaluation Metrics")
            col1, col2 = st.columns(2)
            col1.metric("Mean Absolute Error (MAE)", f"{mae:.2f}")
            col2.metric("Root Mean Squared Error (RMSE)", f"{rmse:.2f}")

            st.subheader("Inventory Optimization Recommendations")
            rec1, rec2, rec3, rec4 = st.columns(4)
            rec1.metric("Safety Stock", f"{inventory_policy['safety_stock']:.0f} units")
            rec2.metric("Reorder Point", f"{inventory_policy['reorder_point']:.0f} units")
            rec3.metric("Recommended Order Qty", f"{inventory_policy['recommended_order_qty']:.0f} units")
            rec4.metric("Stock Status", inventory_policy["stock_status"])

            if inventory_policy["inventory_gap"] is not None:
                if inventory_policy["inventory_gap"] > 0:
                    st.error(
                        f"Current inventory is short by {inventory_policy['inventory_gap']:.0f} units "
                        "relative to the reorder point."
                    )
                else:
                    st.success(
                        f"Current inventory is above reorder point by "
                        f"{abs(inventory_policy['inventory_gap']):.0f} units."
                    )
            
            st.subheader("Forecast vs Actual Sales")
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.plot(train.index, train['Sales'], label='Training Data')
            ax.plot(test.index, test['Sales'], label='Actual Sales')
            ax.plot(test.index, predictions, label='Forecasted Sales', color='red', linestyle='--')
            ax.plot(
                future_forecast.index,
                future_forecast.values,
                label='Future Forecast',
                color='green',
                linestyle=':'
            )
            ax.set_title('Retail Inventory Demand Forecasting')
            ax.set_xlabel('Date')
            ax.set_ylabel('Sales Quantity')
            ax.legend()
            st.pyplot(fig)
else:
    st.warning("Please click 'Generate/Reset Historical Data' on the sidebar to proceed.")
