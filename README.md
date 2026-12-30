# Pizza Sales Analysis

Sales analysis and interactive dashboard built with Python, SQL (SQLite), Pandas, NumPy,
Matplotlib, Seaborn and Streamlit.

## Business questions
- What are total revenue, orders, pizzas sold and average order value?
- Which pizzas sell the most and least?
- How do sales differ by category and size?
- How do sales change by day and month, and which hours are busiest?

## Dataset
[Maven Analytics: Pizza Place Sales](https://mavenanalytics.io/data-playground/pizza-place-sales),
a year of sales from a **fictitious** pizza place. It is not Domino's data and this project is not
affiliated with Domino's. Put `orders.csv`, `order_details.csv`, `pizzas.csv` and
`pizza_types.csv` in `data/raw/`.

## Run
```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python eda.py                 # quality report, SQL results, charts
streamlit run app.py          # dashboard
```

## Structure
```
app.py            Streamlit dashboard
eda.py            EDA and SQL report
src/data.py       loading and cleaning
src/analysis.py   metrics
src/charts.py     visualisations
src/database.py   SQLite runner
sql/queries.sql   business queries
data/raw/         dataset CSVs
```

## Findings
Add 3 to 5 findings from your own run of `eda.py`, plus a dashboard screenshot.
