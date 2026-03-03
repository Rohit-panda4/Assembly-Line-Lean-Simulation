
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from analyze_real_data import analyze_secom_data

def visualize_defect_distribution(data):
    """
    Visualizes the distribution of passed and failed wafers.
    """
    if data is None:
        print("No data to visualize. Please run the analysis script first.")
        return

    # --- Visualization ---
    plt.style.use('seaborn-v0_8-darkgrid') # Use a modern seaborn style
    fig, ax = plt.subplots(figsize=(8, 6))

    # Create a countplot
    sns.countplot(x='Pass/Fail', data=data, ax=ax, palette=['#2ecc71', '#e74c3c'])

    # Set titles and labels
    ax.set_title('Distribution of Passed and Failed Wafers', fontsize=16)
    ax.set_xlabel('Wafer Status', fontsize=12)
    ax.set_ylabel('Number of Wafers', fontsize=12)
    ax.set_xticklabels(['Passed', 'Failed'])

    # Add annotations
    for p in ax.patches:
        ax.annotate(f'{int(p.get_height())}', 
                    (p.get_x() + p.get_width() / 2., p.get_height()), 
                    ha='center', va='center', 
                    xytext=(0, 9), 
                    textcoords='offset points', fontsize=12)

    # Create images directory if it doesn't exist
    if not os.path.exists('images'):
        os.makedirs('images')

    # Save the figure
    plt.savefig('images/defect_distribution.png')
    print("\nVisualization saved to images/defect_distribution.png")

if __name__ == "__main__":
    # First, run the analysis to get the cleaned and merged data
    print("Running data analysis to get the latest data...")
    analyzed_data = analyze_secom_data()
    
    # Now, visualize the distribution
    print("\nGenerating visualization for defect distribution...")
    visualize_defect_distribution(analyzed_data)
