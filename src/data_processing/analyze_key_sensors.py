
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from analyze_real_data import analyze_secom_data

def analyze_key_sensor_features(data):
    """
    Performs a focused analysis on the most important sensor features identified by the models.
    """
    if data is None:
        print("No data to visualize. Please run the analysis script first.")
        return

    # Consolidate the list of important features from both models
    # From initial model: [103, 33, 129, 59, 205, 519, 213, 247, 351, 341]
    # From improved model: [95, 247, 385, 103, 112, 59, 519, 477, 486, 31]
    key_features_indices = sorted(list(set([103, 33, 129, 59, 205, 519, 213, 247, 351, 341, 95, 385, 112, 477, 486, 31])))
    
    # Get the column names from their indices (since column names are just numbers)
    # The feature columns are the first 590 columns
    key_feature_columns = data.columns[key_features_indices]
    
    print("--- Focused Analysis on Key Sensors ---")
    print(f"Analyzing the following {len(key_feature_columns)} key sensor features:")
    print(key_feature_columns.tolist())

    # Filter the data for these key features plus the target variable
    df_to_plot = data[list(key_feature_columns) + ['Pass/Fail']]

    # Melt the dataframe for faceting
    df_melted = df_to_plot.melt(id_vars='Pass/Fail', 
                                var_name='Sensor Feature', 
                                value_name='Signal Value')

    # --- Visualization ---
    print("\nGenerating detailed box plots for each key sensor...")
    plt.style.use('seaborn-v0_8-darkgrid')
    g = sns.catplot(
        x='Pass/Fail',
        y='Signal Value',
        col='Sensor Feature',
        data=df_melted,
        kind='box',
        col_wrap=4,  # Arrange in a grid
        height=4,
        aspect=1.2,
        sharey=False, # Each sensor has its own scale
        palette=['#2ecc71', '#e74c3c']
    )

    # Set titles and labels
    g.fig.suptitle('Signal Distributions of Key Sensors for Passed vs. Failed Wafers', fontsize=18, y=1.03)
    g.set_axis_labels("Wafer Status", "Sensor Signal Value")
    g.set_xticklabels(['Passed', 'Failed'])
    g.set_titles("Sensor {col_name}")

    # Adjust layout
    plt.tight_layout(rect=[0, 0, 1, 0.97])

    if not os.path.exists('images'):
        os.makedirs('images')
    plt.savefig('images/key_sensor_analysis.png')
    print("\nFinal analysis visualization saved to images/key_sensor_analysis.png")

if __name__ == "__main__":
    print("Loading and cleaning data for final analysis...")
    analyzed_data = analyze_secom_data()
    
    analyze_key_sensor_features(analyzed_data)
