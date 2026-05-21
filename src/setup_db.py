# ============================================================
# FILE: src/setup_db.py
# PURPOSE: Create MySQL database, table, and load data
# Run this ONCE to set up the MySQL database
# ============================================================

import pandas as pd
import mysql.connector    # MySQL library for Python
import os

# ── MySQL Connection Settings ──────────────────────────────
# Change HOST, USER, PASSWORD as per your MySQL installation
DB_CONFIG = {
    "host"    : "localhost",    # MySQL server location
    "user"    : "root",         # Your MySQL username
    "password": "your_password" # Your MySQL password (CHANGE THIS)
}

DB_NAME = "retail_sales_db"    # Database we will create

# ── Step 1: Connect to MySQL ───────────────────────────────
print("Connecting to MySQL...")
try:
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    print("✅ Connected to MySQL!")
except mysql.connector.Error as e:
    print(f"❌ Connection failed: {e}")
    print("   Make sure MySQL is running and credentials are correct.")
    exit(1)

# ── Step 2: Create Database ────────────────────────────────
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
cursor.execute(f"USE {DB_NAME}")
print(f"✅ Database '{DB_NAME}' ready!")

# ── Step 3: Create Table ───────────────────────────────────
create_table_sql = """
CREATE TABLE IF NOT EXISTS sales (
    row_id        INT,
    order_id      VARCHAR(50),
    order_date    DATE,
    ship_date     DATE,
    ship_mode     VARCHAR(50),
    customer_id   VARCHAR(50),
    customer_name VARCHAR(100),
    segment       VARCHAR(50),
    country       VARCHAR(50),
    city          VARCHAR(100),
    state         VARCHAR(100),
    postal_code   VARCHAR(20),
    region        VARCHAR(50),
    product_id    VARCHAR(50),
    category      VARCHAR(50),
    sub_category  VARCHAR(50),
    product_name  VARCHAR(255),
    sales         DECIMAL(10,2)
)
"""
cursor.execute(create_table_sql)
print("✅ Table 'sales' created!")

# ── Step 4: Load Cleaned CSV Data ─────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
csv_path = os.path.join(BASE_DIR, "data", "cleaned_sales.csv")

df = pd.read_csv(csv_path)
print(f"✅ Loaded CSV: {len(df)} rows")

# ── Step 5: Clear old data and insert new ─────────────────
cursor.execute("DELETE FROM sales")  # Clean insert

insert_sql = """
INSERT INTO sales VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s, %s, %s
)
"""

# Prepare rows as list of tuples
rows = []
for _, row in df.iterrows():
    rows.append((
        int(row["Row ID"]),
        row["Order ID"],
        str(row["Order Date"])[:10],   # Keep only date part YYYY-MM-DD
        str(row["Ship Date"])[:10],
        row["Ship Mode"],
        row["Customer ID"],
        row["Customer Name"],
        row["Segment"],
        row["Country"],
        row["City"],
        row["State"],
        str(row["Postal Code"]),
        row["Region"],
        row["Product ID"],
        row["Category"],
        row["Sub-Category"],
        row["Product Name"],
        float(row["Sales"])
    ))

# executemany is faster than looping individual inserts
cursor.executemany(insert_sql, rows)
conn.commit()

print(f"✅ Inserted {len(rows)} rows into MySQL!")

cursor.close()
conn.close()
print("\n✅ MySQL setup complete!")
print("   You can now run queries from sql/queries.sql in MySQL Workbench.")
