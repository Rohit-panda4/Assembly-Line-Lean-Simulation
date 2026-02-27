
# Assembly Line Lean Simulation

This project uses discrete-event simulation to model, analyze, and compare a Printed Circuit Board (PCB) assembly line\'s performance before and after implementing Lean manufacturing principles. It provides a data-driven case for process improvement, quantifying the impact on lead time, throughput, cost, and quality.

## Project Idea

The core idea is to demonstrate the power of simulation in operational decision-making. By creating a digital twin of both the current (inefficient) and a proposed future (lean) assembly line, we can accurately forecast the benefits of capital-intensive changes—like installing automated inspection systems—before committing resources. This project serves as a practical example of applying industrial engineering and data science principles to achieve significant business outcomes.

---

## The Results: A Transformation Visualized

The simulation revealed transformative improvements across all key metrics. The future state is not just an incremental improvement; it\'s a leap forward in efficiency and quality.

### KPI Dashboard

![KPI Dashboard](./outputs/kpi_dashboard.png)

### Comparison Table

| Metric                        | Current State | Future State | Improvement      |
| ----------------------------- | ------------- | ------------ | ---------------- |
| **Average Lead Time (min)**   | 346.4         | 21.3         | **-93.9%**       |
| **Value-Added Ratio (%)**     | 1.2%          | 15.8%        | **+1216.7%**     |
| **Defect Rate (%)**           | 5.6%          | 0.4%         | **-92.9%**       |
| **Throughput (units/hour)**   | 30.0          | 41.5         | **+38.3%**       |
| **Total Annual Savings**      | -            | **₹13.6 Crores** | -               |

### Visual Analysis

**Lead Time Distribution:** The future state shows a much faster and more predictable lead time, with the vast majority of units finishing in under 30 minutes, compared to the wide and slow distribution of the current state.

![Lead Time Distribution](./outputs/lead_time_distribution.png)

**Value-Added vs. Waiting Time:** Waiting time, a primary form of manufacturing waste, is drastically reduced in the future state, leading to a much higher value-added ratio.

![Value vs. Wait Time](./outputs/value_vs_wait_comparison.png)

---

## How to Set Up and Run in VSCode

Follow these steps to set up and run the project in a Visual Studio Code environment.

### Prerequisites

1.  **Visual Studio Code:** [Download here](https://code.visualstudio.com/)
2.  **Nix Package Manager:** The project uses a `shell.nix` file to create a reproducible environment with all necessary Python packages. [Install Nix here](https://nixos.org/download.html).
3.  **(Optional) direnv:** To automatically load the Nix environment when you open the project. [Install direnv here](https://direnv.net/).

### Step-by-Step Guide

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/Rohit-panda4/Assembly-Line-Lean-Simulation.git
    cd Assembly-Line-Lean-Simulation
    ```

2.  **Open in VSCode:**
    ```bash
    code .
    ```

3.  **Activate the Nix Environment:**
    Open a new terminal in VSCode (`Ctrl+` `). The Nix environment provides all the required Python libraries (`simpy`, `pandas`, `matplotlib`, etc.).
    
    If you have `direnv` installed and enabled for VSCode, this step will be automatic. Otherwise, run the following command in the terminal:
    ```bash
    nix-shell
    ```
    Your terminal prompt should change, indicating you are inside the development environment.

4.  **Run the Complete Workflow:**
    Execute the following commands in order. The scripts are designed to be run sequentially.

    ```bash
    # 1. Simulate the current, inefficient state
    python3 src/current_state_simulation.py

    # 2. Simulate the improved, future state
    python3 src/future_state_simulation.py

    # 3. Calculate metrics and generate a comparison spreadsheet
    python3 src/metrics_calculator.py

    # 4. Generate visual plots and a KPI dashboard
    python3 src/visualizer.py
    ```

5.  **Review the Results:**
    -   **Raw Data:** Check the `data/` directory for `current_state_results.csv` and `future_state_results.csv`.
    -   **Reports & Visuals:** Check the `outputs/` directory for the Excel comparison (`before_after_comparison.xlsx`) and PNG image plots.
    -   **Project Report:** Read the full analysis in `docs/project_report.md`.

---

## Procedure and Working

The project operates in four main stages:

1.  **Current State Simulation (`current_state_simulation.py`):**
    -   Uses the `simpy` library to create a discrete-event model of the original assembly line.
    -   It simulates processes like SMT, Reflow, a bottleneck manual inspection, and packing, including machine downtimes and high WIP levels.
    -   The output is a CSV file (`current_state_results.csv`) detailing the journey of each PCB unit.

2.  **Future State Simulation (`future_state_simulation.py`):**
    -   Models the proposed lean assembly line.
    -   This version incorporates an automated inspection (AOI) system, reduced batch sizes, improved machine uptime, and a Kanban system to limit WIP.
    -   It generates `future_state_results.csv`.

3.  **Metrics Calculation (`metrics_calculator.py`):**
    -   Reads both CSV files using `pandas`.
    -   Calculates key performance indicators (KPIs) for each state, including lead time, value-added time, defect rates, and throughput.
    -   It performs a financial analysis to estimate the cost savings and generates a detailed comparison in an Excel file (`before_after_comparison.xlsx`).

4.  **Visualization (`visualizer.py`):**
    -   Uses `matplotlib` and `seaborn` to create visual comparisons of the two states.
    -   It generates plots for lead time distribution, a value-added vs. waiting time breakdown, and a summary KPI dashboard, saving them as images in the `outputs/` folder.

---

## Conclusion

This project concretely demonstrates the Six Sigma principle that rigorous, data-driven analysis is the bedrock of process excellence. By following a methodology similar to DMAIC (Define, Measure, Analyze, Improve, Control), we have moved from a problem definition to a verified solution.

-   We **Defined** an inefficient process and **Measured** its performance via simulation.
-   We **Analyzed** the data to pinpoint bottlenecks and waste.
-   We designed and verified an **Improved** state, again through simulation.

Simulation acts as the bridge between "Analyze" and "Improve," allowing us to test hypotheses without risk. The results provide the confidence needed to implement the changes and move to the **Control** phase, ensuring these remarkable gains are sustained.

> *"Without data, you\'re just another person with an opinion." - W. Edwards Deming*

---

Project by Rohit Divekar
