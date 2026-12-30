# Pizza Sales Analysis

An interactive dashboard and sales analysis built with Python, SQL (SQLite), Pandas,
NumPy, Matplotlib, Seaborn, Plotly and Streamlit.

![Dashboard](reports/dashboard.png)

## Business questions
- What are total revenue, orders, pizzas sold and average order value?
- Which pizzas sell the most and least?
- How do sales differ by category and size?
- How do sales change over time, and which hours are busiest?

## Key findings (2015)
- Revenue was $817,860.05 from 21,350 orders and 49,574 pizzas ($38.31 per order).
- The Classic Deluxe sold the most (2,453) and the Brie Carre the fewest (490).
- Classic was the top category by revenue (26.9%).
- Large pizzas brought in 45.9% of revenue.
- July had the highest revenue and October the lowest.
- Orders peaked from 12:00 to 13:59, with a second peak from 17:00 to 18:59.

## Recommendations
- Plan staff and preparation around the lunch and evening peaks.
- Review the price and ingredient costs of the Brie Carre.
- Test a combo offer in September and October and measure the effect.

## Dataset
[Maven Analytics: Pizza Place Sales](https://mavenanalytics.io/data-playground/pizza-place-sales),
a year of sales from a fictitious pizza place. The CSV files are in `data/raw/`.

## How to run
```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python eda.py                 # data checks, SQL results, charts
streamlit run app.py          # dashboard
```

## Project structure
```
app.py            Streamlit dashboard
eda.py            EDA and SQL report
src/              loading, cleaning, metrics, charts, database
sql/queries.sql   business queries
data/raw/         dataset CSV files
```
