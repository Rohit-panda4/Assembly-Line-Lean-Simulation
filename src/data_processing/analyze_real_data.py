
import pandas as pd
import numpy as np

def analyze_secom_data(feature_path='data/secom_features.csv', label_path='data/secom_labels.csv'):
    """
    Loads, cleans, and analyzes the SECOM dataset.
    """
    # Load the features, handling space-separated values
    features = pd.read_csv(feature_path, header=None, sep=' ')
    # The dataset has an extra space at the end of each line, creating an empty column. Remove it.
    features = features.drop(columns=features.columns[-1])
    print(f"Loaded {features.shape[0]} records with {features.shape[1]} sensor features.")

    # Load the labels and timestamps
    labels = pd.read_csv(label_path, header=None, sep=' ')
    labels.columns = ['label', 'timestamp']
    print(f"Loaded {labels.shape[0]} labels and timestamps.")

    # --- Data Cleaning ---
    # Replace NaN values. A common strategy for this dataset is to fill with the mean of the column.
    # This is a simplification; more advanced imputation could be used later.
    print("\nCleaning data by filling missing values with the mean of each feature...")
    features_cleaned = features.apply(lambda x: x.fillna(x.mean()), axis=0)

    # --- Data Merging ---
    # Combine features and labels into a single DataFrame
    # The label column indicates Pass (-1) or Fail (1)
    data = pd.concat([features_cleaned, labels['label']], axis=1)
    # Rename label for clarity
    data.rename(columns={'label': 'Pass/Fail'}, inplace=True)
    # Change labels from -1/1 to 0/1 for easier interpretation (0=Pass, 1=Fail)
    data['Pass/Fail'] = data['Pass/Fail'].replace({-1: 0, 1: 1})
    
    # --- Initial Analysis ---
    print("\n--- Initial Data Analysis ---")
    total_records = len(data)
    failed_units = data['Pass/Fail'].sum()
    passed_units = total_records - failed_units
    defect_rate = (failed_units / total_records) * 100

    print(f"Total Wafers Processed: {total_records}")
    print(f"Passed Wafers: {passed_units}")
    print(f"Failed Wafers: {failed_units}")
    print(f"Overall Defect Rate: {defect_rate:.2f}%")
    
    return data

if __name__ == "__main__":
    analyzed_data = analyze_secom_data()
    print("\nAnalysis complete. The script has processed the real-world sensor data.")
