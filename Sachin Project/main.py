from data_generator import generate_retail_data
from forecasting_model import train_and_evaluate
import os

if __name__ == "__main__":
    print("="*50)
    print(" Retail Inventory Optimization - Demand Forecasting ")
    print("="*50)
    
    data_file = "retail_sales.csv"
    
    # Step 1: Ensure data is available
    if not os.path.exists(data_file):
        print("\nStep 1: Generating historical sales data...")
        generate_retail_data(data_file)
    else:
        print(f"\nStep 1: Found existing historical data: {data_file}")
        
    # Step 2: Train model and evaluate
    print("\nStep 2: Starting Demand Forecasting Modeling...")
    results = train_and_evaluate(data_file)

    policy = results["inventory_policy"]
    print("\nStep 3: Inventory Optimization Summary")
    print(f"- Safety Stock: {policy['safety_stock']:.2f}")
    print(f"- Reorder Point: {policy['reorder_point']:.2f}")
    print(f"- Recommended Order Quantity: {policy['recommended_order_qty']:.2f}")
    
    print("\nProcess Complete! Please check 'forecast_results.png' for visual output.")
    print("="*50)
