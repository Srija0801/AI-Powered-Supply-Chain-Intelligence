#  AI-Powered Supply Chain Intelligence and Demand Forecasting

<p align="center">

**An end-to-end machine learning solution for retail demand forecasting and inventory optimization.**

</p>

<p align="center">

[ Live Dashboard](https://srija0801-ai-powered-supply-chain-intellige-dashboardapp-wwckg0.streamlit.app/) · [💻 GitHub Repository](https://github.com/Srija0801/AI-Powered-Supply-Chain-Intelligence)

</p>

---

##  Project Overview

AI-Powered Supply Chain Intelligence and Demand Forecasting is an end-to-end machine learning project designed to help businesses make data-driven decisions about product demand and inventory management.

The project uses the **M5 Retail Dataset** to analyze historical sales patterns, forecast future demand using LightGBM, and generate inventory recommendations based on forecast-driven demand.

An interactive Streamlit dashboard brings together forecasting results, inventory optimization insights, model evaluation metrics, and inventory alerts in one place.

##  Project Objectives

- Analyze historical retail sales and identify demand patterns.
- Build a machine learning model to forecast future product demand.
- Evaluate forecasting performance using time-series validation.
- Compare historical-demand-based and forecast-driven inventory policies.
- Identify products and stores that may require higher reorder points.
- Present actionable insights through an interactive dashboard.

##  Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | LightGBM, Scikit-learn |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Data Storage | CSV, Parquet |
| Development | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

##  Dataset

**Dataset:** M5 Forecasting - Accuracy (Walmart Retail Dataset)

The dataset contains historical daily sales information for retail products across multiple stores and categories.

| Dataset characteristic | Value |
|---|---:|
| Product-store series | 30,490 |
| Historical sales records | 58.33 million |
| Historical period | January 2011 – April 2016 |
| Product categories | Foods, Household, Hobbies |

For model experiments and rolling-origin evaluation, a sample of 300 product-store series was used.

##  Project Workflow

1. **Data Understanding:** Explore sales, calendar and pricing datasets.
2. **Data Preparation:** Clean and transform retail sales data and prepare model-ready datasets.
3. **Feature Engineering:** Develop calendar, lag and rolling demand features.
4. **Demand Forecasting:** Train a LightGBM model to predict future demand.
5. **Model Evaluation:** Evaluate predictions using rolling-origin validation and forecasting metrics.
6. **Inventory Optimization:** Compare historical and forecast-driven reorder point policies.
7. **Dashboard Development:** Present forecasting and inventory insights through Streamlit.
8. **Deployment:** Publish the dashboard using Streamlit Community Cloud.

##  Machine Learning Model

**LightGBM (Light Gradient Boosting Machine)** is used for demand forecasting.

The model uses engineered historical demand and calendar-related features to predict product-store demand over a 28-day forecasting horizon.

### Forecast Evaluation

Validation results from the baseline experiment:

| Metric | Result |
|---|---:|
| MAE | 0.8687 |
| RMSE | 1.7143 |
| WAPE | 75.59% |
| Bias | -5.95% |

### Rolling-Origin Evaluation

The model was also evaluated using six rolling-origin validation folds.

| Metric | Mean Result |
|---|---:|
| MAE | 0.8310 |
| RMSE | 1.7184 |
| WAPE | 79.39% |
| Bias | +4.27% |

Rolling-origin validation evaluates forecasting performance across multiple historical forecast origins rather than relying on a single validation split.

**Evaluation scope:** The experiments use 300 sampled product-store series. The evaluation folds were also used for early stopping, so these results should not be interpreted as performance on a completely untouched test set.

## 📦 Inventory Optimization

The inventory optimization module compares two approaches:

- **Historical-demand-based policy:** Calculates reorder points using historical demand.
- **Forecast-driven policy:** Uses predicted demand to estimate future inventory requirements.

The project calculates reorder point recommendations and compares the resulting inventory requirements.

### Inventory Insights

| Indicator | Result |
|---|---:|
| Inventory combinations evaluated | 300 |
| Forecast-driven demand coverage proxy | 93.00% |
| Potential stockout combinations | 21 |
| Historical-policy potential stockout combinations | 23 |

These are analytical estimates based on the available project data, not results from a live warehouse simulation.

##  Interactive Dashboard

The Streamlit dashboard contains five modules:

### 1. Executive Overview
- Key project metrics and business insights.
- Product category sales distribution.
- Summary of demand and inventory findings.

### 2. Demand Forecasting
- Actual versus predicted demand.
- Forecast error analysis.
- Category-wise forecasting performance.
- Forecast summary.

### 3. Inventory Optimization
- Historical versus forecast-driven reorder points.
- Inventory policy comparison.
- Inventory coverage insights.

### 4. Inventory Alerts
- Identify increased reorder point requirements.
- Filter by store and product category.
- View the largest reorder point increases.
- Export inventory alerts as CSV.

### 5. Model Performance
- Rolling-origin validation results.
- MAE and RMSE comparisons.
- WAPE analysis.
- Forecast bias evaluation.

##  Project Structure

```text
AI-Powered-Supply-Chain-Intelligence/
│
├── dashboard/
│   ├── app.py
│   ├── components/
│   │   ├── overview.py
│   │   ├── forecasting.py
│   │   ├── inventory_optimization.py
│   │   ├── inventory_alerts.py
│   │   └── model_performance.py
│   │
│   ├── utils/
│   │   └── data_loader.py
│   │
│   ├── assets/
│   │   └── style.css
│   │
│   └── .streamlit/
│       └── config.toml
│
├── deployment_data/
│   ├── lightgbm_validation_predictions.csv
│   ├── final_inventory_policy_summary.csv
│   ├── inventory_policy_comparison.parquet
│   └── rolling_origin_results.csv
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   └── 02_data_preparation.ipynb
│
├── requirements.txt
├── .gitignore
└── README.md
```

##  Run the Project Locally

### Prerequisites

- Python 3.10 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/Srija0801/AI-Powered-Supply-Chain-Intelligence.git
```

### 2. Navigate to the project directory

```bash
cd AI-Powered-Supply-Chain-Intelligence
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open locally in your browser.

##  Live Deployment

The application is deployed using **Streamlit Community Cloud**.

**Live Application:**

https://srija0801-ai-powered-supply-chain-intellige-dashboardapp-wwckg0.streamlit.app/

**GitHub Repository:**

https://github.com/Srija0801/AI-Powered-Supply-Chain-Intelligence

## ⚠️ Limitations

- Model experiments and rolling-origin evaluation currently cover 300 sampled product-store series rather than the complete dataset.
- Rolling-origin evaluation folds were used for early stopping.
- Inventory coverage and stockout indicators are analytical proxies, not measured real-world service levels.
- The dashboard uses precomputed forecasting and inventory datasets.
- Real-time sales and warehouse inventory integrations are not currently implemented.

##  Future Improvements

- Extend forecasting experiments to the complete product-store dataset.
- Compare LightGBM with additional forecasting approaches.
- Improve forecasting accuracy through further feature engineering and hyperparameter tuning.
- Incorporate real-time sales and inventory data.
- Add detailed stockout simulation and service-level evaluation.
- Develop automated inventory replenishment recommendations.
- Improve monitoring and retraining workflows.

##  Author

**Srija Thodenga**

B.Tech – Computer Science and Engineering

[GitHub](https://github.com/Srija0801) · [LinkedIn](https://www.linkedin.com/in/srija-thodenga/)

---

<p align="center">

**Built with Python, LightGBM and Streamlit.**

</p>
