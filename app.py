import pandas as pd
import plotly.express as px
import streamlit as st
from src.data import load_raw, clean, SIZE_ORDER

st.set_page_config(page_title="Pizza Sales Report", page_icon="🍕", layout="wide")
CATS = {"Chicken": "#F2DFBF", "Classic": "#E8A45C", "Supreme": "#C96F45", "Veggie": "#A93A34"}
SIZES = {"S": "#D93F55", "M": "#BCCB5A", "L": "#91B30B", "XL": "#F2798C", "XXL": "#06A6B7"}
st.markdown("""<style>
.stApp{background:linear-gradient(135deg,#0A1440,#1F3566)}
h1{color:#F6D365;text-align:center}
.card{border-radius:12px;padding:14px;text-align:center;color:#fff;margin-bottom:8px}
.card b{display:block;font-size:1.7rem}
</style>""", unsafe_allow_html=True)


@st.cache_data
def get_data():
    return clean(load_raw())


def draw(where, fig, title):
    fig.update_layout(title=title, template="plotly_dark", height=380,
                      paper_bgcolor="rgba(255,255,255,0.06)", plot_bgcolor="rgba(0,0,0,0)",
                      margin=dict(l=20, r=20, t=60, b=20), legend_title_text="")
    where.plotly_chart(fig, theme=None)


try:
    data = get_data()
except FileNotFoundError as error:
    st.error(str(error))
    st.stop()

st.title("🍕 Pizza sales report")
first, last = data["date"].min().date(), data["date"].max().date()
f1, f2 = st.columns(2)
dates = f1.date_input("Date range", (first, last), min_value=first, max_value=last)
cats = f2.multiselect("Category", list(CATS), default=list(CATS))
if len(dates) != 2:
    st.info("Pick an end date.")
    st.stop()
df = data[data["date"].dt.date.between(*dates) & data["category"].isin(cats)]
if df.empty:
    st.warning("No sales match these filters.")
    st.stop()

revenue, orders, pizzas = df["revenue"].sum(), df["order_id"].nunique(), df["quantity"].sum()
kpis = [("💰 Total revenue", f"${revenue:,.0f}", "#C2410C"),
        ("🧾 Avg order value", f"${revenue / orders:,.2f}", "#BE185D"),
        ("🍕 Pizzas sold", f"{pizzas:,}", "#4D7C0F"),
        ("📦 Total orders", f"{orders:,}", "#0E7490"),
        ("🔢 Pizzas per order", f"{pizzas / orders:.2f}", "#6D28D9")]
for col, (label, value, color) in zip(st.columns(5), kpis):
    col.markdown(f'<div class="card" style="background:{color}">{label}<b>{value}</b></div>',
                 unsafe_allow_html=True)

home, sellers = st.tabs(["Home", "Best and worst sellers"])
with home:
    a, b = st.columns(2)
    hourly = df.groupby(["hour", "category"], as_index=False)["quantity"].sum()
    draw(a, px.bar(hourly, x="hour", y="quantity", color="category", color_discrete_map=CATS),
         "Pizzas sold by hour")
    # week 1 contains 1 January; weeks start on Sunday
    week = df["date"].dt.strftime("%U").astype(int) + int(first.replace(month=1, day=1).weekday() != 6)
    weekly = df.groupby(week.rename("week"))["order_id"].nunique().reset_index()
    fig = px.area(weekly, x="week", y="order_id", color_discrete_sequence=["#E8A45C"])
    fig.add_hline(y=weekly["order_id"].mean(), line_dash="dash", line_color="#F6D365")
    draw(b, fig, "Weekly orders (dashed line is the average)")

    c, d, e = st.columns(3)
    by_cat = df.groupby("category", as_index=False)["revenue"].sum()
    draw(c, px.pie(by_cat, names="category", values="revenue", hole=0.6,
                   color="category", color_discrete_map=CATS), "Revenue by category")
    by_size = df.groupby("size")["revenue"].sum().reindex(SIZE_ORDER).dropna()
    share = (100 * by_size / by_size.sum()).rename("share").reset_index()
    fig = px.bar(share, x="share", y="size", orientation="h", color="size",
                 color_discrete_map=SIZES, text_auto=".1f")
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(showlegend=False)
    draw(d, fig, "Revenue share by size (%)")
    both = df.groupby("category").agg(Pizzas=("quantity", "sum"),
                                      Orders=("order_id", "nunique")).reset_index()
    draw(e, px.bar(both, y="category", x=["Pizzas", "Orders"], orientation="h", barmode="group",
                   color_discrete_sequence=["#F28E2B", "#4E79A7"], text_auto=True),
         "Pizzas and orders by category")

with sellers:
    totals = df.groupby("pizza").agg(Revenue=("revenue", "sum"), Quantity=("quantity", "sum"),
                                     Orders=("order_id", "nunique")).reset_index()
    metric = st.radio("Rank by", ["Revenue", "Quantity", "Orders"], horizontal=True)
    left, right = st.columns(2)
    for col, part, title, scale in [(left, totals.nlargest(5, metric), "Top 5", "Tealgrn"),
                                    (right, totals.nsmallest(5, metric), "Bottom 5", "Sunset")]:
        fig = px.bar(part, x=metric, y="pizza", orientation="h", color=metric,
                     color_continuous_scale=scale)
        fig.update_yaxes(autorange="reversed", title="")
        fig.update_layout(coloraxis_showscale=False)
        draw(col, fig, f"{title} by {metric.lower()}")
