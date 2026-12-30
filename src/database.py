"""Run the business queries in sql/queries.sql on an in-memory SQLite database."""
import sqlite3
from pathlib import Path
import pandas as pd

QUERIES = Path(__file__).resolve().parents[1] / "sql" / "queries.sql"


def run_queries(df):
    with sqlite3.connect(":memory:") as con:
        df.assign(date=df["date"].dt.strftime("%Y-%m-%d")).to_sql("sales", con, index=False)
        results = {}
        for block in QUERIES.read_text().split("-- name:")[1:]:
            title, query = block.split("\n", 1)
            results[title.strip()] = pd.read_sql(query, con)
    return results
