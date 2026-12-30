"""Data quality report, SQL answers and saved charts."""
from pathlib import Path
from src import analysis, charts
from src.data import load_raw, clean
from src.database import run_queries

FIGURES = Path(__file__).parent / "reports" / "figures"


def main():
    raw = load_raw()
    for name, table in raw.items():
        print(f"{name}: shape={table.shape}, missing={int(table.isna().sum().sum())}, "
              f"duplicates={int(table.duplicated().sum())}")
    df = clean(raw)
    print(df[["quantity", "price", "revenue"]].describe().round(2))
    for title, result in run_queries(df).items():
        print(f"\n{title}\n{result.to_string(index=False)}")
    FIGURES.mkdir(parents=True, exist_ok=True)
    plots = {
        "monthly": charts.line(analysis.total_by(df, "month"), "Monthly revenue", "USD"),
        "category": charts.bar(analysis.total_by(df, "category"), "Revenue by category", "USD"),
        "hours": charts.bar(analysis.orders_by_hour(df), "Orders by hour", "Orders"),
    }
    for name, fig in plots.items():
        fig.savefig(FIGURES / f"{name}.png", dpi=150)


if __name__ == "__main__":
    main()
