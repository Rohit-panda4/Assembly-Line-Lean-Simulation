
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_output_directory():
    """Creates the 'outputs' directory if it doesn't exist."""
    if not os.path.exists('outputs'):
        os.makedirs('outputs')

def plot_lead_time_distribution(df_current, df_future, filename="outputs/lead_time_distribution.png"):
    """Plots the distribution of lead times for current vs. future state."""
    print("🎨 Generating Lead Time Distribution plot...")
    plt.figure(figsize=(12, 7))
    sns.histplot(df_current['lead_time'] / 60, color="red", label='Current State', kde=True, element="step", stat="density")
    sns.histplot(df_future['lead_time'] / 60, color="green", label='Future State', kde=True, element="step", stat="density")
    plt.title('Lead Time Distribution: Current vs. Future State', fontsize=16)
    plt.xlabel('Lead Time (Minutes)', fontsize=12)
    plt.ylabel('Density', fontsize=12)
    plt.legend()
    plt.grid(True)
    plt.savefig(filename)
    plt.close()
    print(f"✅ Plot saved to {filename}")

def plot_value_vs_wait_time(df_current, df_future, filename="outputs/value_vs_wait_comparison.png"):
    """Plots a comparison of value-added vs. waiting time."""
    print("🎨 Generating Value-Added vs. Waiting Time plot...")
    
    current_metrics = {
        "Value-Added Time": df_current['value_added_time'].mean(),
        "Waiting Time": df_current['waiting_time'].mean()
    }
    future_metrics = {
        "Value-Added Time": df_future['value_added_time'].mean(),
        "Waiting Time": df_future['waiting_time'].mean()
    }

    df_plot = pd.DataFrame([current_metrics, future_metrics], index=['Current State', 'Future State'])
    
    df_plot.plot(kind='bar', stacked=True, figsize=(10, 7), color=['#2ca02c', '#d62728'])
    
    plt.title('Value-Added Time vs. Waiting Time', fontsize=16)
    plt.ylabel('Average Time (Seconds)', fontsize=12)
    plt.xticks(rotation=0)
    plt.legend(title="Time Type")
    plt.grid(axis='y')
    plt.savefig(filename)
    plt.close()
    print(f"✅ Plot saved to {filename}")


def plot_kpi_comparison(df_current, df_future, filename="outputs/kpi_dashboard.png"):
    """Creates a dashboard of KPI comparisons."""
    print("🎨 Generating KPI Comparison Dashboard...")
    
    # Calculate metrics
    current_throughput = len(df_current) / (df_current['end_time'].max() / 3600)
    future_throughput = len(df_future) / (df_future['end_time'].max() / 3600)
    current_defect_rate = df_current['defect_occurred'].mean() * 100
    future_defect_rate = df_future['defect_occurred'].mean() * 100
    current_lead_time = df_current['lead_time'].mean() / 60
    future_lead_time = df_future['lead_time'].mean() / 60

    fig, axes = plt.subplots(1, 3, figsize=(20, 6))
    fig.suptitle('Key Performance Indicator (KPI) Dashboard', fontsize=20, y=1.03)

    # Throughput
    sns.barplot(x=['Current', 'Future'], y=[current_throughput, future_throughput], ax=axes[0], palette=['salmon', 'lightgreen'])
    axes[0].set_title('Throughput (Units per Hour)', fontsize=14)
    axes[0].set_ylabel('Units/Hour')
    for i, v in enumerate([current_throughput, future_throughput]):
        axes[0].text(i, v / 2, f'{v:.1f}', ha='center', va='center', color='white', fontweight='bold', fontsize=12)


    # Defect Rate
    sns.barplot(x=['Current', 'Future'], y=[current_defect_rate, future_defect_rate], ax=axes[1], palette=['salmon', 'lightgreen'])
    axes[1].set_title('Defect Rate (%)', fontsize=14)
    axes[1].set_ylabel('Percentage (%)')
    for i, v in enumerate([current_defect_rate, future_defect_rate]):
        axes[1].text(i, v / 2, f'{v:.1f}%', ha='center', va='center', color='white', fontweight='bold', fontsize=12)

    # Lead Time
    sns.barplot(x=['Current', 'Future'], y=[current_lead_time, future_lead_time], ax=axes[2], palette=['salmon', 'lightgreen'])
    axes[2].set_title('Average Lead Time (Minutes)', fontsize=14)
    axes[2].set_ylabel('Minutes')
    for i, v in enumerate([current_lead_time, future_lead_time]):
        axes[2].text(i, v / 2, f'{v:.1f}', ha='center', va='center', color='white', fontweight='bold', fontsize=12)

    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"✅ Dashboard saved to {filename}")


def run_visualizer():
    """Main function to run the visualization script."""
    print("🚀 Starting Visualization...")
    create_output_directory()
    
    try:
        df_current = pd.read_csv('data/current_state_results.csv')
        df_future = pd.read_csv('data/future_state_results.csv')
    except FileNotFoundError as e:
        print(f"Error: {e}. Please run the simulations first.")
        return

    # Generate all plots
    plot_lead_time_distribution(df_current, df_future)
    plot_value_vs_wait_time(df_current, df_future)
    plot_kpi_comparison(df_current, df_future)

    print("🎉 Visualization complete! Check the 'outputs' directory for plots.")

if __name__ == "__main__":
    run_visualizer()
