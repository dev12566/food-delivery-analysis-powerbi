# Food Delivery Operations & Customer Analytics

**Stack:** Python, Pandas, SQL, Power BI

## 1. Project Overview

This portfolio project analyzes food-delivery orders to understand **demand, revenue, delivery operations and customer experience**. The analysis focuses on how ordering hour, city, food category, traffic, weather, distance and delivery method relate to operational performance.

> **Dataset note:** The included dataset is synthetically generated for educational and portfolio practice. It should not be presented as proprietary or real company data.

## 2. Business Questions

- Which cities and food categories generate the most revenue?
- What are the peak ordering hours?
- How does traffic affect delivery time and customer ratings?
- Does delivery distance increase delivery time?
- How does weather affect delivery performance?
- Which delivery method is used most often?
- How does delivery time relate to customer ratings?
- What is the cancellation rate?

## 3. Dataset

The dataset contains 20,000 orders from January to June 2025 and includes:

- Order and customer identifiers
- Order timestamp
- City and food category
- Order value and delivery fee
- Delivery distance and delivery method
- Traffic and weather conditions
- Delivery time and customer rating
- Order status and net revenue

## 4. Repository Structure

```text
Food-Delivery-Analysis/
├── food_delivery_data.csv
├── analysis.py
├── analysis.sql
├── requirements.txt
├── README.md
└── analysis_outputs/
    ├── kpis.csv
    ├── city_performance.csv
    ├── hourly_performance.csv
    ├── category_performance.csv
    ├── traffic_impact.csv
    ├── weather_impact.csv
    ├── delivery_method_performance.csv
    ├── distance_impact.csv
    ├── rating_vs_delivery_time.csv
    ├── day_of_week_performance.csv
    ├── correlations.csv
    └── *.png
```

## 5. Python Analysis

Run:

```bash
pip install -r requirements.txt
python analysis.py
```

The script performs data cleaning, KPI calculation, grouped business analysis and visualization. Results are saved automatically in `analysis_outputs/`.

## 6. SQL Analysis

`analysis.sql` contains business-oriented queries for:

1. Overall KPIs
2. City performance
3. Peak ordering hours
4. Food-category performance
5. Traffic impact
6. Weather impact
7. Delivery-method comparison
8. Distance vs delivery time
9. Customer experience by delivery-time band
10. Cancellation analysis
11. Day-of-week performance
12. High-volume operational periods

The queries assume the CSV has been imported into a table named `food_delivery`.

## 7. Power BI Dashboard

Build a one-page executive dashboard with:

### KPI cards
- Total Orders
- Net Revenue
- Average Order Value
- Average Delivery Time
- Average Rating
- Cancellation Rate

### Recommended visuals
- **Line chart:** Orders by Hour
- **Bar chart:** Revenue by City
- **Bar chart:** Revenue by Food Category
- **Column chart:** Average Delivery Time by Traffic
- **Column chart:** Average Delivery Time by Weather
- **Line/column chart:** Orders and Revenue by Month
- **Bar chart:** Average Rating by Delivery-Time Band
- **Bar chart:** Orders by Delivery Method

### Slicers
- City
- Food Category
- Traffic Condition
- Weather Condition
- Delivery Method
- Order Status

## 8. Suggested Dashboard Story

Start with the KPI cards, then answer the operational questions from left to right:

**Demand → Revenue → Delivery Operations → Customer Experience**

This makes the dashboard easy for a recruiter or interviewer to understand in less than a minute.

## 9. Key Findings

The exact values should be taken from the generated CSV outputs rather than manually entered into the README. The analysis is designed to identify:

- The highest-revenue city
- The peak ordering hour
- The slowest traffic condition
- The weather condition associated with longer deliveries
- The relationship between distance and delivery time
- The relationship between delivery time and customer ratings
- The highest-revenue food category
- The most-used delivery method

## 10. Business Recommendations

Potential operational actions supported by the analysis include:

- Increase rider capacity during peak ordering hours.
- Use traffic and distance information for delivery allocation.
- Prepare additional operational capacity for slower weather conditions.
- Monitor long-distance deliveries because they can increase delivery times.
- Track customer ratings alongside delivery-time performance.
- Compare city-level performance before allocating riders, restaurants or promotional budgets.

These are analytical recommendations, not claims about a real company's operations.

## 11. Limitations

- The dataset is synthetic.
- Correlation does not establish causation.
- The six-month period may not represent long-term seasonality.
- There are only three cancelled orders, so cancellation analysis is not statistically robust.
- The project does not include actual rider availability, restaurant preparation time, discounts, or customer acquisition cost.

## 12. Interview Pitch

> "I built a food-delivery operations analytics project using Python, SQL and Power BI. I analyzed 20,000 synthetic orders to understand demand, revenue, delivery performance and customer experience. I used Pandas for cleaning and exploratory analysis, SQL for business queries, and Power BI for an interactive dashboard. The main operational focus was understanding peak demand and how traffic, weather and delivery distance affect delivery time and customer ratings."
