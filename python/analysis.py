"""Food Delivery Operations & Customer Analytics

Portfolio analysis using Python/Pandas. The dataset is synthetic and intended
for educational/portfolio practice.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE / "food_delivery_data.csv"
OUT = BASE / "analysis_outputs"
OUT.mkdir(exist_ok=True)

# ------------------------- Load & clean -------------------------
df = pd.read_csv(DATA, parse_dates=["order_time"])
df = df.drop_duplicates(subset="order_id").copy()
df["order_hour"] = df["order_time"].dt.hour
df["order_date"] = df["order_time"].dt.date
df["day_of_week"] = df["order_time"].dt.day_name()
df["month"] = df["order_time"].dt.to_period("M").astype(str)
df["is_delivered"] = df["order_status"].eq("Delivered")

# ------------------------- KPI summary -------------------------
kpis = pd.Series({
    "orders": df["order_id"].nunique(),
    "customers": df["customer_id"].nunique(),
    "restaurants": df["restaurant_id"].nunique(),
    "gross_order_value": df["order_value"].sum(),
    "net_revenue": df["net_revenue"].sum(),
    "average_order_value": df["order_value"].mean(),
    "average_delivery_fee": df["delivery_fee"].mean(),
    "average_delivery_time_min": df["delivery_time_min"].mean(),
    "average_rating": df["rating"].mean(),
    "cancellation_rate_pct": (~df["is_delivered"]).mean() * 100,
    "average_distance_km": df["delivery_distance_km"].mean(),
})
kpis.to_csv(OUT / "kpis.csv", header=["value"])

print("=" * 60)
print("FOOD DELIVERY OPERATIONS & CUSTOMER ANALYTICS")
print("=" * 60)
print(f"Rows: {len(df):,}")
print(f"Orders: {kpis['orders']:,.0f}")
print(f"Net revenue: {kpis['net_revenue']:,.2f}")
print(f"Average order value: {kpis['average_order_value']:,.2f}")
print(f"Average delivery time: {kpis['average_delivery_time_min']:.2f} min")
print(f"Average rating: {kpis['average_rating']:.2f}")
print(f"Cancellation rate: {kpis['cancellation_rate_pct']:.2f}%")

# ------------------------- Business analyses -------------------------
city = df.groupby("city").agg(
    orders=("order_id", "nunique"),
    revenue=("net_revenue", "sum"),
    avg_order_value=("order_value", "mean"),
    avg_delivery_time=("delivery_time_min", "mean"),
    avg_rating=("rating", "mean"),
    avg_distance_km=("delivery_distance_km", "mean"),
).sort_values("revenue", ascending=False)
city.to_csv(OUT / "city_performance.csv")

hourly = df.groupby("order_hour").agg(
    orders=("order_id", "nunique"),
    revenue=("net_revenue", "sum"),
    avg_delivery_time=("delivery_time_min", "mean"),
    avg_rating=("rating", "mean"),
).reset_index()
hourly.to_csv(OUT / "hourly_performance.csv", index=False)

category = df.groupby("food_category").agg(
    orders=("order_id", "nunique"),
    revenue=("net_revenue", "sum"),
    avg_order_value=("order_value", "mean"),
    avg_rating=("rating", "mean"),
).sort_values("revenue", ascending=False)
category.to_csv(OUT / "category_performance.csv")

traffic = df.groupby("traffic_condition").agg(
    orders=("order_id", "nunique"),
    avg_delivery_time=("delivery_time_min", "mean"),
    avg_rating=("rating", "mean"),
    avg_distance_km=("delivery_distance_km", "mean"),
).sort_values("avg_delivery_time", ascending=False)
traffic.to_csv(OUT / "traffic_impact.csv")

weather = df.groupby("weather_condition").agg(
    orders=("order_id", "nunique"),
    avg_delivery_time=("delivery_time_min", "mean"),
    avg_rating=("rating", "mean"),
    avg_distance_km=("delivery_distance_km", "mean"),
).sort_values("avg_delivery_time", ascending=False)
weather.to_csv(OUT / "weather_impact.csv")

method = df.groupby("delivery_method").agg(
    orders=("order_id", "nunique"),
    avg_delivery_time=("delivery_time_min", "mean"),
    avg_rating=("rating", "mean"),
    avg_distance_km=("delivery_distance_km", "mean"),
).sort_values("orders", ascending=False)
method.to_csv(OUT / "delivery_method_performance.csv")

# Distance bands make the operational relationship easier to explain.
df["distance_band"] = pd.cut(
    df["delivery_distance_km"],
    bins=[0, 2, 4, 6, 8, np.inf],
    labels=["0-2 km", "2-4 km", "4-6 km", "6-8 km", "8+ km"],
    include_lowest=True,
)
distance = df.groupby("distance_band", observed=True).agg(
    orders=("order_id", "nunique"),
    avg_delivery_time=("delivery_time_min", "mean"),
    avg_rating=("rating", "mean"),
).reset_index()
distance.to_csv(OUT / "distance_impact.csv", index=False)

# Customer experience: rating vs delivery time bands.
df["delivery_time_band"] = pd.cut(
    df["delivery_time_min"],
    bins=[0, 20, 30, 40, 50, np.inf],
    labels=["<20 min", "20-30 min", "30-40 min", "40-50 min", "50+ min"],
    include_lowest=True,
)
rating_delivery = df.groupby("delivery_time_band", observed=True).agg(
    orders=("order_id", "nunique"),
    avg_rating=("rating", "mean"),
).reset_index()
rating_delivery.to_csv(OUT / "rating_vs_delivery_time.csv", index=False)

# Day of week ordered Monday-Sunday.
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
day = df.groupby("day_of_week").agg(
    orders=("order_id", "nunique"),
    revenue=("net_revenue", "sum"),
    avg_delivery_time=("delivery_time_min", "mean"),
    avg_rating=("rating", "mean"),
).reindex(day_order).reset_index()
day.to_csv(OUT / "day_of_week_performance.csv", index=False)

# Correlations are descriptive, not causal.
correlations = df[["order_value", "delivery_distance_km", "delivery_time_min", "rating", "delivery_fee", "net_revenue"]].corr()
correlations.to_csv(OUT / "correlations.csv")

# ------------------------- Visualizations -------------------------
def save_plot(filename, title):
    plt.title(title)
    plt.tight_layout()
    plt.savefig(OUT / filename, dpi=160, bbox_inches="tight")
    plt.close()

hourly.plot(x="order_hour", y="orders", kind="line", marker="o", figsize=(10, 5))
save_plot("orders_by_hour.png", "Orders by Hour")

city.sort_values("revenue")["revenue"].plot(kind="barh", figsize=(9, 5))
save_plot("revenue_by_city.png", "Net Revenue by City")

traffic["avg_delivery_time"].sort_values().plot(kind="barh", figsize=(9, 5))
save_plot("delivery_time_by_traffic.png", "Average Delivery Time by Traffic Condition")

weather["avg_delivery_time"].sort_values().plot(kind="barh", figsize=(9, 5))
save_plot("delivery_time_by_weather.png", "Average Delivery Time by Weather")

distance.plot(x="distance_band", y="avg_delivery_time", kind="bar", figsize=(9, 5), legend=False)
save_plot("distance_vs_delivery_time.png", "Delivery Distance vs Average Delivery Time")

rating_delivery.plot(x="delivery_time_band", y="avg_rating", kind="bar", figsize=(9, 5), legend=False)
save_plot("rating_vs_delivery_time.png", "Average Rating by Delivery-Time Band")

category.sort_values("revenue")["revenue"].plot(kind="barh", figsize=(9, 5))
save_plot("revenue_by_category.png", "Net Revenue by Food Category")

method["orders"].plot(kind="bar", figsize=(8, 5))
save_plot("orders_by_delivery_method.png", "Orders by Delivery Method")

print("\nTop city by revenue:", city.index[0])
print("Peak ordering hour:", int(hourly.loc[hourly['orders'].idxmax(), 'order_hour']))
print("Slowest traffic condition:", traffic.index[0])
print("Slowest weather condition:", weather.index[0])
print("\nAnalysis files written to:", OUT)
