
from pathlib import Path
import pandas as pd

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Processed data directory
PROCESSED_DIR = BASE_DIR / "deployment_data"


def load_inventory_summary():

    file_path = PROCESSED_DIR / "final_inventory_policy_summary.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)

def load_forecast_predictions():

    file_path = PROCESSED_DIR / "lightgbm_validation_predictions.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)


def load_rolling_origin_results():

    file_path = PROCESSED_DIR / "rolling_origin_results.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)

def load_inventory_comparison():

    file_path = PROCESSED_DIR / "inventory_policy_comparison.parquet"

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_parquet(file_path)