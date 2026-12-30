"""Load, clean and merge the four Pizza Place Sales CSV files."""
from pathlib import Path
import numpy as np
import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
TABLES = ["orders", "order_details", "pizzas", "pizza_types"]
SIZE_ORDER = ["S", "M", "L", "XL", "XXL"]


def load_raw(folder=RAW):
    missing = [f"{t}.csv" for t in TABLES if not (Path(folder) / f"{t}.csv").exists()]
    if missing:
        raise FileNotFoundError(f"Add these files to {folder}: {', '.join(missing)}")
    # latin-1: pizza_types.csv contains non-UTF-8 characters
    return {t: pd.read_csv(Path(folder) / f"{t}.csv", encoding="latin-1") for t in TABLES}


def clean(raw):
    """Return one row per order line with revenue and time features."""
    t = {name: df.drop_duplicates().dropna() for name, df in raw.items()}
    df = (t["order_details"]
          .merge(t["orders"], on="order_id", validate="many_to_one")
          .merge(t["pizzas"], on="pizza_id", validate="many_to_one")
          .merge(t["pizza_types"], on="pizza_type_id", validate="many_to_one"))
    df = df[(df["quantity"] > 0) & (df["price"] > 0)].copy()
    df["date"] = pd.to_datetime(df["date"])
    df["hour"] = pd.to_datetime(df["time"], format="%H:%M:%S").dt.hour
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["day"] = df["date"].dt.day_name()
    df["size"] = df["size"].str.upper().str.strip()
    df["revenue"] = np.round(df["quantity"] * df["price"], 2)
    return df.rename(columns={"name": "pizza"})
