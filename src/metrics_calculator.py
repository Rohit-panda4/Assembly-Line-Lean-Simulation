
import pandas as pd

def calculate_metrics(df):
    """Calculates key metrics from a simulation results DataFrame."""
    if df.empty:
        return {
            "Average Lead Time (min)": 0,
            "Average Value-Added Time (s)": 0,
            "Average Waiting Time (min)": 0,
            "Value-Added Ratio (%)": 0,
            "Defect Rate (%)": 0,
            "Throughput (units/hour)": 0
        }

    lead_time = df['lead_time'].mean()
    value_added_time = df['value_added_time'].mean()
    waiting_time = df['waiting_time'].mean()
    # Ensure lead_time is not zero to avoid division by zero
    value_added_ratio = (value_added_time / lead_time) * 100 if lead_time else 0
    defect_rate = (df['defect_occurred'].sum() / len(df)) * 100
    # Use the total simulation time for throughput calculation
    total_time_hours = df['end_time'].max() / 3600
    throughput = len(df) / total_time_hours if total_time_hours > 0 else 0
    
    return {
        "Average Lead Time (min)": lead_time / 60,
        "Average Value-Added Time (s)": value_added_time,
        "Average Waiting Time (min)": waiting_time / 60,
        "Value-Added Ratio (%)": value_added_ratio,
        "Defect Rate (%)": defect_rate,
        "Throughput (units/hour)": throughput
    }

def compare_metrics(current_state_file, future_state_file, output_file):
    """Compares metrics between current and future state simulations."""
    print("📊 Calculating and Comparing Metrics...")

    try:
        df_current = pd.read_csv(current_state_file)
        df_future = pd.read_csv(future_state_file)
    except FileNotFoundError as e:
        print(f"Error: {e}. Please ensure simulation results exist.")
        return

    metrics_current = calculate_metrics(df_current)
    metrics_future = calculate_metrics(df_future)

    # Create comparison DataFrame
    comparison_df = pd.DataFrame({
        "Metric": list(metrics_current.keys()),
        "Current State": list(metrics_current.values()),
        "Future State": list(metrics_future.values())
    })

    # Calculate Improvement
    comparison_df["Improvement (%)"] = (
        (comparison_df["Future State"] - comparison_df["Current State"]) / 
         abs(comparison_df["Current State"].replace(0, 1)) # Avoid division by zero
    ) * 100

    # For metrics where lower is better (e.g., Lead Time), invert the improvement percentage
    for metric in ["Average Lead Time (min)", "Average Waiting Time (min)", "Defect Rate (%)"]:
        comparison_df.loc[comparison_df['Metric'] == metric, 'Improvement (%)'] *= -1
    
    # Save to Excel
    try:
        with pd.ExcelWriter(output_file, engine='xlsxwriter') as writer:
            comparison_df.to_excel(writer, sheet_name='Before-After Comparison', index=False)
            
            # Get the xlsxwriter workbook and worksheet objects.
            workbook  = writer.book
            worksheet = writer.sheets['Before-After Comparison']

            # Add a header format.
            header_format = workbook.add_format({
                'bold': True,
                'text_wrap': True,
                'valign': 'top',
                'fg_color': '#D7E4BC',
                'border': 1})

            # Write the column headers with the defined format.
            for col_num, value in enumerate(comparison_df.columns.values):
                worksheet.write(0, col_num, value, header_format)

            # Widen columns for readability
            worksheet.set_column('A:A', 30)
            worksheet.set_column('B:E', 18)

        print(f"✅ Comparison report saved to {output_file}")
    except Exception as e:
        print(f"Error writing to Excel file: {e}")


def calculate_financial_impact():
    print("\n💰 FINANCIAL IMPACT ANALYSIS:")
    try:
        current = pd.read_csv('data/current_state_results.csv')
        future = pd.read_csv('data/future_state_results.csv')
        
        # Assumptions
        LABOR_RATE_PER_HOUR = 500  # ₹500/hour
        ANNUAL_PRODUCTION_VOLUME = 50000  # units/year
        MACHINE_COST_PER_HOUR = 800  # ₹800/hour
        DEFECT_COST = 200  # ₹200 per defective unit
        
        # Current state costs
        current_lead_time_hours = current['lead_time'].mean() / 3600
        current_labor_cost = current_lead_time_hours * LABOR_RATE_PER_HOUR
        current_defect_cost = (current['defect_occurred'].sum()/len(current)) * DEFECT_COST
        current_total_per_unit = current_labor_cost + current_defect_cost
        
        # Future state costs
        future_lead_time_hours = future['lead_time'].mean() / 3600
        future_labor_cost = future_lead_time_hours * LABOR_RATE_PER_HOUR
        future_defect_cost = (future['defect_occurred'].sum()/len(future)) * DEFECT_COST
        future_total_per_unit = future_labor_cost + future_defect_cost
        
        # Annual savings
        savings_per_unit = current_total_per_unit - future_total_per_unit
        annual_savings = savings_per_unit * ANNUAL_PRODUCTION_VOLUME
        
        print(f"Current Cost per Unit: ₹{current_total_per_unit:.2f}")
        print(f"Future Cost per Unit: ₹{future_total_per_unit:.2f}")
        print(f"Savings per Unit: ₹{savings_per_unit:.2f}")
        print(f"Annual Production Volume: {ANNUAL_PRODUCTION_VOLUME:,} units")
        print(f"💵 TOTAL ANNUAL SAVINGS: ₹{annual_savings:,.0f} ({annual_savings/100000:.1f} Lakhs)")
    except FileNotFoundError as e:
        print(f"Error during financial analysis: {e}. Make sure CSV files exist.")
    except Exception as e:
        print(f"An unexpected error occurred during financial analysis: {e}")


if __name__ == "__main__":
    compare_metrics(
        'data/current_state_results.csv',
        'data/future_state_results.csv',
        'outputs/before_after_comparison.xlsx'
    )
    calculate_financial_impact()
