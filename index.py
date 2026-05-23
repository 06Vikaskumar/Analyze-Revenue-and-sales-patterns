import pandas as pd
import matplotlib.pyplot as plt

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("sales_data.csv")

# =========================
# SHOW DATA
# =========================

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== COLUMN NAMES =====")
print(df.columns)

# =========================
# DATA CLEANING
# =========================

# Remove null values
df.dropna(inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# =========================
# CONVERT DATE COLUMN
# =========================

df['Date'] = pd.to_datetime(df['Date'])

# =========================
# CREATE NEW COLUMNS
# =========================

# Revenue Column
df['Revenue'] = df['Quantity'] * df['Unit_Price_INR']

# =========================
# EXTRACT DATE DETAILS
# =========================

df['Year'] = df['Date'].dt.year

df['Month'] = df['Date'].dt.month

df['Day'] = df['Date'].dt.day

df['Weekday'] = df['Date'].dt.day_name()

# =========================
# BASIC ANALYSIS
# =========================

print("\n===== BASIC REPORT =====")

print("Total Revenue : ", df['Revenue'].sum())

print("Total Quantity Sold : ", df['Quantity'].sum())

print("Average Revenue : ",
      round(df['Revenue'].mean(), 2))

# =========================
# TOP SELLING PRODUCTS
# =========================

top_products = df.groupby('Product').agg({
    'Quantity': 'sum',
    'Revenue': 'sum'
}).sort_values(by='Revenue', ascending=False)

print("\n===== TOP PRODUCTS =====")

print(top_products)

# =========================
# CITY ANALYSIS
# =========================

city_analysis = df.groupby('City').agg({
    'Revenue': 'sum',
    'Quantity': 'sum'
}).sort_values(by='Revenue', ascending=False)

print("\n===== CITY ANALYSIS =====")

print(city_analysis)

# =========================
# MONTHLY REVENUE
# =========================

monthly_revenue = df.groupby(
    ['Year', 'Month']
)['Revenue'].sum()

print("\n===== MONTHLY REVENUE =====")

print(monthly_revenue)

# =========================
# WEEKDAY SALES
# =========================

weekday_sales = df.groupby(
    'Weekday'
)['Revenue'].sum()

print("\n===== WEEKDAY SALES =====")

print(weekday_sales)

# =========================
# SALESPERSON ANALYSIS
# =========================

salesperson_analysis = df.groupby(
    'Salesperson_ID'
).agg({
    'Revenue': 'sum',
    'Sale_ID': 'count'
}).rename(columns={
    'Revenue': 'Total Sales',
    'Sale_ID': 'Total Orders'
})

print("\n===== TOP SALESPERSON =====")

print(
    salesperson_analysis.sort_values(
        by='Total Sales',
        ascending=False
    ).head(10)
)

# =========================
# MONTHLY GROWTH %
# =========================

monthly_growth = monthly_revenue.pct_change() * 100

print("\n===== MONTHLY GROWTH % =====")

print(monthly_growth)

# =========================
# VISUALIZATION SECTION
# =========================

# 1. Monthly Revenue Trend

monthly_revenue.plot(
    figsize=(10, 5),
    marker='o'
)

plt.title("Monthly Revenue Trend")

plt.xlabel("Month")

plt.ylabel("Revenue")

plt.grid(True)

plt.show()

# =========================
# 2. TOP PRODUCTS BAR CHART
# =========================

top_products['Revenue'].head(5).plot(
    kind='bar',
    figsize=(8, 5)
)

plt.title("Top 5 Products by Revenue")

plt.xlabel("Product")

plt.ylabel("Revenue")

plt.show()

# =========================
# 3. CITY REVENUE PIE CHART
# =========================

city_analysis['Revenue'].plot(
    kind='pie',
    autopct='%1.1f%%',
    figsize=(8, 8)
)

plt.title("Revenue by City")

plt.ylabel("")

plt.show()

# =========================
# 4. WEEKDAY SALES
# =========================

weekday_sales.plot(
    kind='bar',
    figsize=(8, 5)
)

plt.title("Sales by Weekday")

plt.xlabel("Weekday")

plt.ylabel("Revenue")

plt.show()

# =========================
# SAVE REPORTS
# =========================

top_products.to_csv(
    "Top_Products_Report.csv"
)

city_analysis.to_csv(
    "City_Report.csv"
)

salesperson_analysis.to_csv(
    "Salesperson_Report.csv"
)

print("\nReports Saved Successfully!")