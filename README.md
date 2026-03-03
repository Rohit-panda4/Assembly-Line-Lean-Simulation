
# Assembly Line Lean Simulation: A Six Sigma DMAIC Project

This project applies the Six Sigma DMAIC (Define, Measure, Analyze, Improve, Control) methodology to a real-world semiconductor manufacturing dataset. The goal is to analyze sensor data from an assembly line to identify the key factors that lead to wafer defects, and then build a predictive model to improve the defect detection process.

## Project Phases (DMAIC)

*   **Define:** The problem is defined as the financial and material loss caused by wafer defects during manufacturing. The goal is to reduce this loss by identifying its root causes.
*   **Measure:** The initial process is measured by analyzing the SECOM dataset. The baseline performance is established, revealing a **6.64% defect rate**.
*   **Analyze:** The core of the project involves a deep analysis of the sensor data to find the root causes of failure. This includes data cleaning, imputation, and using a RandomForest model to identify the most significant sensor features correlated with defects.
*   **Improve:** An improved predictive model is developed using the SMOTE technique to handle the imbalanced nature of the dataset. This results in a more accurate model for identifying potential failures.
*   **Control:** The findings and the final model from this project provide the basis for the Control phase, where the model could be deployed to monitor the assembly line in real-time, ensuring that process improvements are sustained.

## Project Structure

The project has been refactored into a more organized and maintainable structure:

```
.
├── data/              # Holds the raw and processed dataset
├── reports/           # Contains generated reports and visualizations
│   └── images/
├── scripts/           # Utility scripts, e.g., for downloading data
└── src/               # Main source code
    ├── data_processing/
    ├── models/
    └── visualization/
```

## How to Run the Project

This project uses the Nix package manager to ensure a reproducible environment.

1.  **Enter the development environment:**
    Open your terminal in the project's root directory and run:
    ```bash
    nix-shell
    ```

2.  **Run the Main Analysis Script:**
    Once inside the Nix shell, execute the primary script to run the full data analysis, model training, and evaluation pipeline:
    ```bash
    python src/models/train_improved_model.py
    ```
    This single command will process the data, train the model, and save all output reports and visualizations to the `reports/images/` directory.

## Key Results & Analysis

*   **Initial Defect Rate:** **6.64%**
*   **Model Performance:** An improved `RandomForestClassifier` (using SMOTE) achieved an **accuracy of 93%**. However, its recall for detecting failed wafers is low, indicating that while it is good at identifying passed wafers, it still misses many of the defective ones.
*   **Top 10 Most Important Features:** The analysis identified the top 10 sensor features that are most predictive of wafer failure, providing a clear focus for process improvement efforts.

## Generated Visualizations

The analysis generates several key visualizations, saved in `reports/images/`:

### Improved Confusion Matrix
Shows the performance of the final model in distinguishing between passed and failed wafers.
![Improved Confusion Matrix](reports/images/improved_confusion_matrix.png)

### Key Sensor Analysis
Visualizes the distributions of the most important sensor features, comparing passed and failed wafers.
![Key Sensor Analysis](reports/images/key_sensor_analysis.png)

### Original Confusion Matrix
![Confusion Matrix](reports/images/confusion_matrix.png)

### Defect Distribution
![Defect Distribution](reports/images/defect_distribution.png)

### Sensor Distribution Comparison
![Sensor Distribution Comparison](reports/images/sensor_distribution_comparison.png)

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

### Project by Rohit Divekar

> "In God we trust; all others must bring data." - W. Edwards Deming
