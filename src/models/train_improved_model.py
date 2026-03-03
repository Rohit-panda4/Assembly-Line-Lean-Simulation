
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from imblearn.over_sampling import SMOTE
import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'data_processing'))
from analyze_real_data import analyze_secom_data

def train_and_evaluate_improved_model(data):
    """
    Trains and evaluates a RandomForestClassifier using SMOTE to handle class imbalance.
    """
    if data is None:
        print("No data available for training. Please run the analysis script first.")
        return

    # --- Feature and Target Preparation ---
    X = data.drop('Pass/Fail', axis=1)
    y = data['Pass/Fail']

    # --- Train-Test Split ---
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    # --- SMOTE for Balancing the Training Data ---
    print("\nBalancing the training data using SMOTE...")
    smote = SMOTE(random_state=42)
    X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)

    print(f"Original training set shape: {X_train.shape}")
    print(f"Resampled training set shape: {X_train_resampled.shape}")
    print("Class distribution in resampled data:")
    print(y_train_resampled.value_counts())

    # --- Model Training ---
    print("\nTraining RandomForestClassifier on the balanced dataset...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_resampled, y_train_resampled)

    # --- Model Evaluation ---
    print("\n--- Improved Model Performance ---")
    y_pred = model.predict(X_test)

    # Classification Report
    print("Classification Report:")
    print(classification_report(y_test, y_pred, target_names=['Passed', 'Failed']))

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Predicted Pass', 'Predicted Fail'], 
                yticklabels=['Actual Pass', 'Actual Fail'])
    plt.title('Improved Model Confusion Matrix (with SMOTE)')
    plt.ylabel('Actual Label')
    plt.xlabel('Predicted Label')
    
    if not os.path.exists('reports/images'):
        os.makedirs('reports/images')
    plt.savefig('reports/images/improved_confusion_matrix.png')
    print("Improved confusion matrix saved to reports/images/improved_confusion_matrix.png")

    # --- Feature Importance ---
    print("\n--- Top 10 Most Important Features (from improved model) ---")
    feature_importances = pd.Series(model.feature_importances_, index=X.columns)
    top_10_features = feature_importances.nlargest(10)
    print(top_10_features)

if __name__ == "__main__":
    print("Running data analysis to get the latest data...")
    analyzed_data = analyze_secom_data()
    
    train_and_evaluate_improved_model(analyzed_data)
