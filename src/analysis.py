"""Pandas / NumPy metrics used by the dashboard and EDA script."""
import numpy as np


def kpis(df):
    orders = df["order_id"].nunique()
    revenue = float(np.sum(df["revenue"]))
    return {"revenue": revenue, "orders": orders,
            "pizzas": int(df["quantity"].sum()),
            "aov": revenue / orders if orders else 0.0}


def total_by(df, column, value="revenue"):
    return df.groupby(column)[value].sum()


def orders_by_hour(df):
    return df.groupby("hour")["order_id"].nunique()


def pizza_ranking(df):
    return total_by(df, "pizza", "quantity").sort_values(ascending=False)
