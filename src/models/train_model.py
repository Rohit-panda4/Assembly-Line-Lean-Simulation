
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import os
from analyze_real_data import analyze_secom_data

def train_and_evaluate_model(data):
    """
    Trains a RandomForestClassifier and evaluates its performance.
    """ 
    if data is None:
        print("No data available for training. Please run the analysis script first.")
        return

    # --- Feature and Target Preparation ---
    X = data.drop('Pass/Fail', axis=1)
    y = data['Pass/Fail']

    # --- Train-Test Split ---
    # Stratify by y to ensure the same proportion of pass/fail in train and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    print(f"Data split into {len(X_train)} training samples and {len(X_test)} testing samples.")

    # --- Model Training ---
    # Using a RandomForestClassifier, a good starting point for this type of problem
    print("\nTraining RandomForestClassifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    model.fit(X_train, y_train)

    # --- Model Evaluation ---
    print("\n--- Model Performance ---")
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
    plt.title('Confusion Matrix')
    plt.ylabel('Actual Label')
    plt.xlabel('Predicted Label')
    
    if not os.path.exists('images'):
        os.makedirs('images')
    plt.savefig('images/confusion_matrix.png')
    print("Confusion matrix saved to images/confusion_matrix.png")

    # --- Feature Importance ---
    print("\n--- Top 10 Most Important Features ---")
    feature_importances = pd.Series(model.feature_importances_, index=X.columns)
    top_10_features = feature_importances.nlargest(10)
    print(top_10_features)

if __name__ == "__main__":
    print("Running data analysis to get the latest data...")
    analyzed_data = analyze_secom_data()
    
    train_and_evaluate_model(analyzed_data)
