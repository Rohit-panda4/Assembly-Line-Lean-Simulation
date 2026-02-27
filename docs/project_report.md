
# Project Report: Lean Simulation of PCB Assembly Line

This report details the simulation and analysis of a Printed Circuit Board (PCB) assembly line, comparing its current state to a proposed future state with lean manufacturing improvements.

## 1. Value Stream Mapping

### Current State VSM

- **Bottleneck:** Manual inspection (120s cycle time).
- **High WIP:** 80 units before inspection.
- **Low Value-Added Ratio:** Significant waiting time.

![Current State VSM](https://i.imgur.com/8f5fQJ7.png)

### Future State VSM (Proposed)

- **Automated Inspection (AOI):** Reduced inspection time to 30s.
- **Reduced Batch Sizes:** Improved flow and less WIP.
- **Improved Uptime:** Better machine reliability.
- **Kanban System:** WIP limited to 15 units between stations.

![Future State VSM](https://i.imgur.com/J1xZg7a.png)

---

## 2. Simulation Results: Before vs. After

The simulation results quantify the dramatic impact of the proposed lean improvements.

| Metric                        | Current State | Future State | Improvement      |
| ----------------------------- | ------------- | ------------ | ---------------- |
| **Average Lead Time (min)**   | 346.4         | 21.3         | **-93.9%**       |
| **Value-Added Ratio (%)**     | 1.2%          | 15.8%        | **+1216.7%**     |
| **Defect Rate (%)**           | 5.6%          | 0.4%         | **-92.9%**       |
| **Throughput (units/hour)**   | 30.0          | 41.5         | **+38.3%**       |

---

## 3. Visual Analysis

The following charts provide a visual comparison of the current and future states.

### Lead Time Distribution

*The future state shows a much faster and more predictable lead time.*

![Lead Time Distribution](https://i.imgur.com/3syyf2G.png)

### Value-Added vs. Waiting Time

*Waiting time, a form of waste, is drastically reduced in the future state.*

![Value vs. Wait Time](https://i.imgur.com/u5Y5Y1U.png)

### KPI Dashboard

*A summary of the significant improvements across key metrics.*

![KPI Dashboard](https://i.imgur.com/4xQ3g2R.png)

---

## 4. Financial Impact Analysis

The lean improvements translate to substantial financial savings.

| Metric                       | Value                     |
| ---------------------------- | ------------------------- |
| **Current Cost per Unit**    | ₹2,897.66                 |
| **Future Cost per Unit**     | ₹178.01                   |
| **Savings per Unit**         | **₹2,719.64**             |
| **Annual Production Volume** | 50,000 units              |
| **TOTAL ANNUAL SAVINGS**     | **₹13.6 Crores**          |


---

## 5. Conclusion

The simulation proves that implementing lean principles—automating inspection, reducing batch sizes, and improving machine uptime—can lead to transformative results. The project demonstrates a significant reduction in lead time and costs, coupled with a substantial increase in throughput and quality. The financial analysis reveals a potential annual saving of **₹13.6 Crores**, making a strong business case for these changes.
