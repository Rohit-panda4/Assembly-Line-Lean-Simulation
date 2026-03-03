
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from analyze_real_data import analyze_secom_data

def explore_sensor_distributions(data, num_features=5):
    """
    Visualizes the distributions of the first few sensor features 
    for both passed and failed wafers.
    """
    if data is None:
        print("No data to visualize. Please run the analysis script first.")
        return

    # Select the first 'num_features' and the 'Pass/Fail' column
    features_to_plot = data.columns[:num_features]
    df_to_plot = data[list(features_to_plot) + ['Pass/Fail']]

    # Melt the dataframe to make it suitable for faceting with seaborn
    df_melted = df_to_plot.melt(id_vars='Pass/Fail', 
                                var_name='Sensor Feature', 
                                value_name='Signal Value')

    # --- Visualization ---
    print(f"\nGenerating box plots for the first {num_features} sensor features...")
    plt.style.use('seaborn-v0_8-darkgrid')
    g = sns.catplot(
        x='Pass/Fail', 
        y='Signal Value', 
        col='Sensor Feature',
        data=df_melted, 
        kind='box', 
        col_wrap=3, # Wrap after 3 plots
        height=4, 
        aspect=1.2,
        sharey=False, # Each sensor has a different scale
        palette=['#2ecc71', '#e74c3c']
    )

    # Set titles and labels
    g.fig.suptitle('Distribution of Sensor Signals for Passed vs. Failed Wafers', fontsize=18, y=1.03)
    g.set_axis_labels("Wafer Status", "Sensor Signal Value")
    g.set_xticklabels(['Passed', 'Failed'])
    g.set_titles("Sensor {col_name}")

    # Adjust layout
    plt.tight_layout(rect=[0, 0, 1, 0.97])

    # Create images directory if it doesn't exist
    if not os.path.exists('images'):
        os.makedirs('images')

    # Save the figure
    plt.savefig('images/sensor_distribution_comparison.png')
    print(f"Visualization saved to images/sensor_distribution_comparison.png")

if __name__ == "__main__":
    # First, run the analysis to get the cleaned and merged data
    print("Running data analysis to get the latest data...")
    analyzed_data = analyze_secom_data()
    
    # Now, explore the sensor distributions
    explore_sensor_distributions(analyzed_data, num_features=5)
