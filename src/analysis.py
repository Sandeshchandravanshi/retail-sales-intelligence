# ============================================================
# FILE: src/analysis.py
# PURPOSE: Perform all business analyses on the cleaned data
# STEP 2 of the pipeline - run AFTER clean_data.py
# ============================================================

import pandas as pd
import numpy as np
import os

# ── Load cleaned data ──────────────────────────────────────
print("=" * 55)
print("  AI-Powered Retail Sales Intelligence - Analysis")
print("=" * 55)

BASE_DIR     = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEANED_PATH = os.path.join(BASE_DIR, "data", "cleaned_sales.csv")

# Read the cleaned CSV created by clean_data.py
df = pd.read_csv(CLEANED_PATH, parse_dates=["Order Date", "Ship Date"])
print(f"✅ Loaded cleaned data: {df.shape[0]} rows, {df.shape[1]} columns\n")

# ── Analysis 1: Total Sales Overview ──────────────────────
print("=" * 55)
print("ANALYSIS 1: Total Sales Overview")
print("=" * 55)

total_sales    = df["Sales"].sum()                    # Sum all sales values
avg_sales      = df["Sales"].mean()                   # Average sale per order
total_orders   = df["Order ID"].nunique()             # Unique order count
total_customers = df["Customer ID"].nunique()         # Unique customers
total_products = df["Product ID"].nunique()           # Unique products

print(f"  💰 Total Revenue    : ₹{total_sales:,.2f}")
print(f"  📦 Total Orders     : {total_orders:,}")
print(f"  👥 Unique Customers : {total_customers:,}")
print(f"  🛍️  Unique Products  : {total_products:,}")
print(f"  📊 Avg Sale Value   : ₹{avg_sales:,.2f}")

# ── Analysis 2: Top 10 Products by Sales ──────────────────
print("\n" + "=" * 55)
print("ANALYSIS 2: Top 10 Products by Sales")
print("=" * 55)

# Group by product name, sum their sales, sort descending, take top 10
top10_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
top10_products.columns = ["Product Name", "Total Sales"]
top10_products["Total Sales"] = top10_products["Total Sales"].round(2)
print(top10_products.to_string(index=False))

# ── Analysis 3: Region-wise Sales ─────────────────────────
print("\n" + "=" * 55)
print("ANALYSIS 3: Region-wise Sales")
print("=" * 55)

region_sales = (
    df.groupby("Region")["Sales"]
    .agg(["sum", "mean", "count"])   # Multiple aggregations at once
    .reset_index()
)
region_sales.columns = ["Region", "Total Sales", "Avg Sale", "No. of Orders"]
region_sales = region_sales.sort_values("Total Sales", ascending=False)
region_sales["Total Sales"] = region_sales["Total Sales"].round(2)
region_sales["Avg Sale"]    = region_sales["Avg Sale"].round(2)
print(region_sales.to_string(index=False))

# ── Analysis 4: Category-wise Sales ───────────────────────
print("\n" + "=" * 55)
print("ANALYSIS 4: Category-wise Sales")
print("=" * 55)

category_sales = (
    df.groupby("Category")["Sales"]
    .agg(["sum", "count", "mean"])
    .reset_index()
)
category_sales.columns = ["Category", "Total Sales", "No. of Orders", "Avg Sale"]

# Calculate what % each category contributes to total revenue
category_sales["% Share"] = (
    (category_sales["Total Sales"] / category_sales["Total Sales"].sum()) * 100
).round(2)

category_sales = category_sales.sort_values("Total Sales", ascending=False)
print(category_sales.to_string(index=False))

# ── Analysis 5: Sub-Category Analysis ─────────────────────
print("\n" + "=" * 55)
print("ANALYSIS 5: Sub-Category Analysis")
print("=" * 55)

subcategory_sales = (
    df.groupby(["Category", "Sub-Category"])["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
)
subcategory_sales["Sales"] = subcategory_sales["Sales"].round(2)
print(subcategory_sales.to_string(index=False))

# ── Analysis 6: Monthly Sales Trend ───────────────────────
print("\n" + "=" * 55)
print("ANALYSIS 6: Monthly Sales Trend")
print("=" * 55)

# Create a Year-Month column for grouping (e.g. '2017-01')
df["Year-Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = (
    df.groupby("Year-Month")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Year-Month")
)
monthly_sales["Sales"] = monthly_sales["Sales"].round(2)
monthly_sales["Year-Month"] = monthly_sales["Year-Month"].astype(str)
print(monthly_sales.tail(12).to_string(index=False))  # Show last 12 months

# ── Analysis 7: Customer Segment Analysis ─────────────────
print("\n" + "=" * 55)
print("ANALYSIS 7: Customer Segment Analysis")
print("=" * 55)

segment_analysis = (
    df.groupby("Segment").agg(
        Total_Sales   = ("Sales", "sum"),
        Avg_Sale      = ("Sales", "mean"),
        No_of_Orders  = ("Order ID", "count"),
        Unique_Customers = ("Customer ID", "nunique")
    ).reset_index()
    .sort_values("Total_Sales", ascending=False)
)
segment_analysis["Total_Sales"] = segment_analysis["Total_Sales"].round(2)
segment_analysis["Avg_Sale"]    = segment_analysis["Avg_Sale"].round(2)
print(segment_analysis.to_string(index=False))

# ── Analysis 8: State-wise Sales ──────────────────────────
print("\n" + "=" * 55)
print("ANALYSIS 8: Top 15 States by Sales")
print("=" * 55)

state_sales = (
    df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(15)
    .reset_index()
)
state_sales.columns = ["State", "Total Sales"]
state_sales["Total Sales"] = state_sales["Total Sales"].round(2)
print(state_sales.to_string(index=False))

# ── Analysis 9: Shipping Mode Analysis ────────────────────
print("\n" + "=" * 55)
print("ANALYSIS 9: Shipping Mode Preference")
print("=" * 55)

ship_mode = (
    df.groupby("Ship Mode")["Sales"]
    .agg(["count", "sum", "mean"])
    .reset_index()
)
ship_mode.columns = ["Ship Mode", "Orders", "Total Sales", "Avg Sale"]
ship_mode = ship_mode.sort_values("Total Sales", ascending=False)
print(ship_mode.to_string(index=False))

# ── Save key results to CSV for the report ─────────────────
RESULTS_DIR = os.path.join(BASE_DIR, "data")

top10_products.to_csv(os.path.join(RESULTS_DIR, "top10_products.csv"), index=False)
region_sales.to_csv(os.path.join(RESULTS_DIR, "region_sales.csv"), index=False)
category_sales.to_csv(os.path.join(RESULTS_DIR, "category_sales.csv"), index=False)
subcategory_sales.to_csv(os.path.join(RESULTS_DIR, "subcategory_sales.csv"), index=False)
monthly_sales.to_csv(os.path.join(RESULTS_DIR, "monthly_sales.csv"), index=False)
segment_analysis.to_csv(os.path.join(RESULTS_DIR, "segment_analysis.csv"), index=False)
state_sales.to_csv(os.path.join(RESULTS_DIR, "state_sales.csv"), index=False)

print("\n✅ All analysis results saved to data/ folder")
print("=" * 55)
print("analysis.py completed successfully!")
print("=" * 55)
