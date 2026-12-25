
# AI-Powered Supply Chain Intelligence and Demand Forecasting

An end-to-end machine learning project that combines demand forecasting and inventory optimization to support data-driven supply chain decisions.

## Project Overview

This project uses the M5 retail dataset to analyze historical sales patterns, forecast product demand, and generate inventory recommendations.

The forecasting component uses LightGBM, while the inventory module compares historical-demand-based and forecast-driven inventory policies.

## Key Features

- Retail sales data preparation and exploratory analysis
- Demand forecasting using LightGBM
- Rolling-origin model evaluation
- Forecast error and bias analysis
- Inventory reorder point optimization
- Inventory alerts for increased reorder requirements
- Interactive analytics dashboard built with Streamlit

## Technology Stack

- Python
- Pandas and NumPy
- LightGBM
- Scikit-learn
- Plotly
- Streamlit
- Parquet

## Dashboard Modules

1. Executive Overview
2. Demand Forecasting
3. Inventory Optimization
4. Inventory Alerts
5. Model Performance

## Project Structure

```text
supply-chain-intelligence/
├── dashboard/
│   ├── app.py
│   ├── components/
│   ├── utils/
│   ├── assets/
│   └── .streamlit/
├── deployment_data/
├── data/
├── notebooks/
├── requirements.txt
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd supply-chain-intelligence
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

## Evaluation Scope and Limitations

- Model experiments use a sample of 300 product-store series.
- Rolling-origin evaluation is used to assess forecasting performance.
- Inventory recommendations are analytical estimates, not results from a live warehouse simulation.
- The dashboard uses precomputed datasets.

## Future Improvements

- Expand model evaluation across the complete dataset.
- Add additional forecasting models and compare performance.
- Integrate real-time sales and inventory data.
- Develop more detailed stockout and service-level simulations.
- Deploy the dashboard to a cloud platform.

## Author

Srija Thodenga
