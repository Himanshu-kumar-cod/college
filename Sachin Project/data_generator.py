import pandas as pd
import numpy as np

def generate_retail_data(filename="retail_sales.csv"):
    np.random.seed(42)
    dates = pd.date_range(start="2021-01-01", end="2023-12-31", freq='D')
    
    # Base trend: Gradual increase in sales over time
    trend = np.linspace(50, 100, len(dates))
    
    # Seasonality (weekly and yearly)
    day_of_week = dates.dayofweek
    # Higher sales on weekends (Friday, Saturday, Sunday)
    weekly_seasonality = np.where(day_of_week >= 4, 30, 0)
    
    day_of_year = dates.dayofyear
    # Yearly pattern (e.g., holiday season peaks)
    yearly_seasonality = 20 * np.sin(2 * np.pi * day_of_year / 365)
    
    # Random Noise corresponding to external factors
    noise = np.random.normal(0, 10, len(dates))
    
    sales = trend + weekly_seasonality + yearly_seasonality + noise
    sales = np.maximum(sales, 0) # No negative sales allowed
    
    df = pd.DataFrame({
        'Date': dates,
        'Sales': sales.astype(int)
    })
    
    df.to_csv(filename, index=False)
    print(f"Data generated and saved to {filename}")

if __name__ == "__main__":
    generate_retail_data()
