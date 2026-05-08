import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.holtwinters import ExponentialSmoothing


def load_sales_data(filename="retail_sales.csv"):
    df = pd.read_csv(filename)
    df["Date"] = pd.to_datetime(df["Date"])
    df.set_index("Date", inplace=True)
    return df


def calculate_inventory_policy(
    demand_series,
    lead_time_days=7,
    service_level_z=1.65,
    review_period_days=7,
    current_inventory=None,
):
    avg_daily_demand = float(demand_series.mean())
    demand_std = float(demand_series.std(ddof=1))
    if np.isnan(demand_std):
        demand_std = 0.0

    # Safety stock uses demand variability during lead time.
    safety_stock = service_level_z * demand_std * np.sqrt(lead_time_days)
    reorder_point = (avg_daily_demand * lead_time_days) + safety_stock
    recommended_order_qty = max(
        0.0,
        (avg_daily_demand * (lead_time_days + review_period_days)) + safety_stock,
    )

    stock_status = "Inventory level unavailable"
    inventory_gap = None
    if current_inventory is not None:
        inventory_gap = float(reorder_point - current_inventory)
        if current_inventory <= reorder_point:
            stock_status = "Reorder now"
        else:
            stock_status = "Sufficient inventory"

    return {
        "avg_daily_demand": avg_daily_demand,
        "demand_std": demand_std,
        "lead_time_days": int(lead_time_days),
        "service_level_z": float(service_level_z),
        "review_period_days": int(review_period_days),
        "safety_stock": float(safety_stock),
        "reorder_point": float(reorder_point),
        "recommended_order_qty": float(recommended_order_qty),
        "current_inventory": current_inventory,
        "inventory_gap": inventory_gap,
        "stock_status": stock_status,
    }


def train_and_evaluate(filename="retail_sales.csv", forecast_horizon=30):
    print("Loading historical sales data...")
    df = load_sales_data(filename)

    train_size = int(len(df) * 0.8)
    train, test = df.iloc[:train_size], df.iloc[train_size:]

    print("Training Exponential Smoothing (Holt-Winters) Time-Series model...")
    model = ExponentialSmoothing(
        train["Sales"],
        trend="add",
        seasonal="add",
        seasonal_periods=7,
    )
    fitted_model = model.fit()

    print("Generating validation forecasts...")
    predictions = fitted_model.forecast(len(test))

    mae = mean_absolute_error(test["Sales"], predictions)
    rmse = np.sqrt(mean_squared_error(test["Sales"], predictions))

    print("Generating future demand forecast...")
    future_index = pd.date_range(
        start=df.index.max() + pd.Timedelta(days=1),
        periods=forecast_horizon,
        freq="D",
    )
    future_forecast = fitted_model.forecast(forecast_horizon)
    future_forecast.index = future_index

    inventory_policy = calculate_inventory_policy(future_forecast)

    print("-" * 35)
    print("Model Evaluation Metrics:")
    print(f"Mean Absolute Error (MAE): {mae:.2f}")
    print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
    print("-" * 35)
    print("Inventory Optimization Recommendations:")
    print(f"Avg Daily Demand: {inventory_policy['avg_daily_demand']:.2f}")
    print(f"Safety Stock: {inventory_policy['safety_stock']:.2f}")
    print(f"Reorder Point: {inventory_policy['reorder_point']:.2f}")
    print(
        "Recommended Order Quantity: "
        f"{inventory_policy['recommended_order_qty']:.2f}"
    )
    print("-" * 35)

    plt.figure(figsize=(14, 7))
    plt.plot(train.index, train["Sales"], label="Training Data (Historical)")
    plt.plot(test.index, test["Sales"], label="Actual Sales (Ground Truth)")
    plt.plot(
        test.index,
        predictions,
        label="Forecasted Sales (Validation)",
        color="red",
        linestyle="--",
    )
    plt.plot(
        future_forecast.index,
        future_forecast.values,
        label="Future Forecast (Action Window)",
        color="green",
        linestyle=":",
    )

    plt.title("Retail Demand Forecasting and Inventory Planning")
    plt.xlabel("Date")
    plt.ylabel("Sales Quantity")
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.savefig("forecast_results.png", bbox_inches="tight")
    print("Results plotted and saved to 'forecast_results.png'")

    return {
        "metrics": {"mae": float(mae), "rmse": float(rmse)},
        "inventory_policy": inventory_policy,
        "future_forecast": future_forecast,
        "train": train,
        "test": test,
        "predictions": predictions,
    }


if __name__ == "__main__":
    import os

    if os.path.exists("retail_sales.csv"):
        train_and_evaluate()
    else:
        print("Error: retail_sales.csv not found. Please run data_generator.py first.")
