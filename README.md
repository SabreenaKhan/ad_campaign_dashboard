# 📊 Ad Campaign Performance Dashboard

An interactive analytics dashboard built with Python and Streamlit that ingests digital ad campaign logs, calculates key performance metrics (CTR, CPC, CPM), and automatically flags low-performing ad campaigns for optimization.

---

## 🛠️ Key Features

* **Automated Data Processing**: Calculates critical digital marketing metrics:
  * **CTR (Click-Through Rate)**: $(\text{Clicks} / \text{Impressions}) \times 100$
  * **CPC (Cost Per Click)**: $\text{Spend} / \text{Clicks}$
  * **CPM (Cost Per Mille)**: $(\text{Spend} / \text{Impressions}) \times 1000$
* **Automated Anomaly Flags**: Automatically flags campaigns with **CTR < 1.0%** as `Needs Attention` to enable proactive campaign health management.
* **Interactive Visualization**: Real-time KPI summary cards and dynamic performance bar charts.
* **Flexible Data Input**: Supports live CSV file uploads or instant sample data generation.

---

## 💻 Tech Stack

* **Language**: Python 3.x
* **Data Processing**: Pandas, NumPy
* **Visualization**: Matplotlib
* **Dashboard Framework**: Streamlit

---
