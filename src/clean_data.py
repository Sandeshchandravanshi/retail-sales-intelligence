# ============================================================
# FILE: src/clean_data.py
# PURPOSE: Load raw data, clean it, and save as cleaned CSV
# STEP 1 of the pipeline - always run this FIRST
# ============================================================

import pandas as pd   # For data manipulation
import numpy as np    # For numerical operations
import os             # For file path handling

# ── Step 1: Load the raw CSV dataset ──────────────────────
print("=" * 50)
print("STEP 1: Loading raw data...")
print("=" * 50)

# Build path relative to this file's location (works from any directory)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PATH     = os.path.join(BASE_DIR, "data", "train.csv")
CLEANED_PATH = os.path.join(BASE_DIR, "data", "cleaned_sales.csv")

# Read the CSV file into a DataFrame
df = pd.read_csv(RAW_PATH)

print(f"✅ Data loaded successfully!")
print(f"   Rows: {df.shape[0]}  |  Columns: {df.shape[1]}")

# ── Step 2: Show initial info ──────────────────────────────
print("\nColumn names in dataset:")
print(df.columns.tolist())

print("\nData types of each column:")
print(df.dtypes)

# ── Step 3: Check for NULL / missing values ─────────────
print("\n" + "=" * 50)
print("STEP 2: Checking for NULL values...")
print("=" * 50)

null_counts = df.isnull().sum()
print(null_counts)
print(f"\nTotal missing values: {null_counts.sum()}")

# ── Step 4: Handle missing values ──────────────────────────
print("\n" + "=" * 50)
print("STEP 3: Handling missing values...")
print("=" * 50)

# 'Postal Code' has 11 missing values – fill with 0 (unknown)
# We don't drop rows because other columns (Sales, Region) are still useful
df["Postal Code"] = df["Postal Code"].fillna(0)
print("✅ Filled missing Postal Codes with 0")

# Drop any remaining rows where Sales is missing (Sales is our main metric)
before = len(df)
df.dropna(subset=["Sales"], inplace=True)
after = len(df)
print(f"✅ Dropped {before - after} rows with missing Sales values")

# ── Step 5: Remove duplicate rows ──────────────────────────
print("\n" + "=" * 50)
print("STEP 4: Removing duplicates...")
print("=" * 50)

before = len(df)
df.drop_duplicates(inplace=True)   # Remove fully duplicate rows
after = len(df)
print(f"✅ Removed {before - after} duplicate rows")
print(f"   Remaining rows: {after}")

# ── Step 6: Convert date columns to datetime format ────────
print("\n" + "=" * 50)
print("STEP 5: Converting date columns to datetime...")
print("=" * 50)

# 'Order Date' and 'Ship Date' are strings like '01/03/2017'
# Converting them lets us do date math (month, year, difference etc.)
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y", dayfirst=True)
df["Ship Date"]  = pd.to_datetime(df["Ship Date"],  format="%d/%m/%Y", dayfirst=True)

print(f"✅ Order Date dtype: {df['Order Date'].dtype}")
print(f"✅ Ship Date  dtype: {df['Ship Date'].dtype}")

# ── Step 7: Add useful derived columns ─────────────────────
print("\n" + "=" * 50)
print("STEP 6: Adding derived columns...")
print("=" * 50)

# Extract year and month from Order Date for trend analysis later
df["Order Year"]  = df["Order Date"].dt.year          # e.g. 2017
df["Order Month"] = df["Order Date"].dt.month         # e.g. 3 (March)
df["Order Month Name"] = df["Order Date"].dt.strftime("%b")  # e.g. 'Mar'

# How many days did shipping take? (useful business metric)
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

print("✅ Added: Order Year, Order Month, Order Month Name, Shipping Days")

# ── Step 8: Standardize text columns ──────────────────────
# Strip leading/trailing spaces from all string (object) columns
# This prevents bugs like 'West ' ≠ 'West'
str_cols = df.select_dtypes(include="str").columns
df[str_cols] = df[str_cols].apply(lambda col: col.str.strip())
print("✅ Stripped whitespace from all text columns")

# ── Step 9: Final validation ───────────────────────────────
print("\n" + "=" * 50)
print("STEP 7: Final data validation...")
print("=" * 50)

print(f"Final shape: {df.shape}")
print(f"Null values remaining: {df.isnull().sum().sum()}")
print(f"Duplicates remaining: {df.duplicated().sum()}")
print(f"\nSales column statistics:")
print(df["Sales"].describe().round(2))

# ── Step 10: Save cleaned data ─────────────────────────────
df.to_csv(CLEANED_PATH, index=False)
print(f"\n✅ Cleaned data saved to: {CLEANED_PATH}")
print("=" * 50)
print("clean_data.py completed successfully!")
print("=" * 50)
