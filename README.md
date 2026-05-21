# AI-Powered Retail Sales Intelligence System

> A complete Data Analytics project built with Python, Pandas, NumPy, MySQL, Excel, Matplotlib and Seaborn — no complex libraries, no frameworks, just clean professional code.

---

## Project Overview

This project analyzes a retail sales dataset (9,800 rows) and extracts actionable business intelligence using a step-by-step data pipeline. It covers everything a real data analyst does — data cleaning, analysis, visualization, database queries, AI-style recommendations, and automated report generation.

**Why this project is resume-worthy:**
- End-to-end data pipeline (raw CSV → cleaned data → analysis → charts → Excel report)
- Real dataset with real business insights
- SQL + Python + Excel — the exact stack used in most data analyst jobs
- Rule-based AI engine (no API, no ML library needed)

---

## Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3.x | Core programming language |
| Pandas | Data loading, cleaning, analysis |
| NumPy | Numerical operations |
| Matplotlib | Chart generation |
| Seaborn | Enhanced statistical charts |
| openpyxl | Excel report generation |
| MySQL | Database storage and SQL queries |
| mysql-connector-python | Connect Python to MySQL |

---

## Folder Structure

```
retail_sales_intelligence/
│
├── data/
│   ├── train.csv                  ← Original raw dataset (your input)
│   ├── cleaned_sales.csv          ← Cleaned data (output of clean_data.py)
│   ├── top10_products.csv         ← Top 10 products by sales
│   ├── region_sales.csv           ← Region-wise aggregated sales
│   ├── category_sales.csv         ← Category breakdown
│   ├── subcategory_sales.csv      ← Sub-category breakdown
│   ├── monthly_sales.csv          ← Month-by-month trend
│   ├── segment_analysis.csv       ← Customer segment analysis
│   ├── state_sales.csv            ← Top 15 states by revenue
│   └── ai_insights.csv            ← Generated AI recommendations
│
├── src/
│   ├── clean_data.py              ← Step 1: Data cleaning
│   ├── analysis.py                ← Step 2: Business analysis
│   ├── visualization.py           ← Step 3: Chart generation
│   ├── ai_insights.py             ← Step 4: AI recommendations
│   ├── report_generator.py        ← Step 5: Excel report
│   └── setup_db.py                ← Optional: MySQL setup
│
├── sql/
│   └── queries.sql                ← 10 SQL queries with explanations
│
├── charts/
│   ├── top10_products.png
│   ├── category_sales_pie.png
│   ├── monthly_sales_trend.png
│   ├── correlation_heatmap.png
│   ├── region_orders_countplot.png
│   ├── sales_distribution.png
│   └── segment_category_sales.png
│
├── reports/
│   └── sales_report.xlsx          ← Final professional Excel report
│
├── run_all.py                     ← ONE command runs the full pipeline
├── requirements.txt               ← All dependencies
└── README.md                      ← This file
```

---

## Installation Steps

### Step 1 — Clone / Download the project

```bash
# Download and unzip, or clone if on GitHub
cd Desktop
# Place the retail_sales_intelligence folder here
```

### Step 2 — Open in VS Code

```bash
code retail_sales_intelligence
```

### Step 3 — Create a Virtual Environment (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 4 — Install all dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Place your dataset

Make sure `train.csv` is inside the `data/` folder.

### Step 6 — Run the entire project with ONE command

```bash
python run_all.py
```

That's it! All outputs will be generated automatically.

---

## Running Individual Scripts

If you want to run step-by-step (useful for learning):

```bash
# Step 1: Clean the data
python src/clean_data.py

# Step 2: Analyze the data
python src/analysis.py

# Step 3: Generate all charts
python src/visualization.py

# Step 4: Generate AI insights
python src/ai_insights.py

# Step 5: Generate Excel report
python src/report_generator.py
```

---

## MySQL Setup (Optional)

If you want to also use MySQL:

1. Install MySQL from https://dev.mysql.com/downloads/
2. Open `src/setup_db.py` and change your password:
   ```python
   "password": "your_actual_password"
   ```
3. Run:
   ```bash
   python src/setup_db.py
   ```
4. Open `sql/queries.sql` in MySQL Workbench and run queries

---

## Output Screenshots

### Chart 1 — Top 10 Products by Sales
*(See charts/top10_products.png)*

### Chart 2 — Category-wise Sales Pie Chart
*(See charts/category_sales_pie.png)*

### Chart 3 — Monthly Sales Trend Line Chart
*(See charts/monthly_sales_trend.png)*

### Chart 4 — Correlation Heatmap
*(See charts/correlation_heatmap.png)*

### Chart 5 — Region Orders Count Plot
*(See charts/region_orders_countplot.png)*

### Chart 6 — Sales Distribution Histogram
*(See charts/sales_distribution.png)*

### Chart 7 — Segment × Category Grouped Bar
*(See charts/segment_category_sales.png)*

### Excel Report
*(See reports/sales_report.xlsx — 7 sheets with KPIs and charts)*

---

## File-by-File Explanation

---

### `src/clean_data.py`

**What it does:**
Loads the raw `train.csv`, checks for null values, removes duplicates, converts `Order Date` and `Ship Date` to proper datetime format, adds derived columns (year, month, shipping days), strips whitespace, and saves `cleaned_sales.csv`.

**Why it is used:**
Raw data is always messy. Before any analysis, you must clean it. Garbage in = garbage out. This is called the ETL (Extract, Transform, Load) step in data engineering.

**Beginner explanation:**
Think of it like washing vegetables before cooking. The raw data has formatting issues, missing values, and inconsistent types. This script fixes all that so the rest of the pipeline works correctly.

**Interview explanation:**
"I implemented a data cleaning pipeline using Pandas. I handled 11 missing Postal Code values using `fillna()`, ensured zero duplicates via `drop_duplicates()`, parsed date strings using `pd.to_datetime()` with explicit format strings to avoid ambiguity, and engineered features like `Shipping Days` and `Order Month` for downstream analysis."

---

### `src/analysis.py`

**What it does:**
Loads `cleaned_sales.csv` and computes 9 business analyses: total revenue KPIs, top 10 products, region-wise sales, category-wise breakdown, sub-category analysis, monthly trend, customer segment analysis, state-wise top 15, and shipping mode stats. Saves each result as a CSV.

**Why it is used:**
Analysis transforms data into insight. A business doesn't care about raw rows — it wants to know "which product makes the most money?" and "which region is underperforming?"

**Beginner explanation:**
Think of it like a school report card. The raw marks are the data. Analysis summarizes them into grades, rankings, and totals that are actually useful for decision-making.

**Interview explanation:**
"I used Pandas `groupby()` with multiple aggregations (`sum`, `mean`, `count`, `nunique`) to compute business KPIs. I used `pct_change()` for trend analysis, and `to_period('M')` for monthly grouping. All intermediate results were persisted as CSVs to decouple analysis from visualization."

---

### `src/visualization.py`

**What it does:**
Reads the cleaned data and analysis CSVs, generates 7 publication-quality charts using Matplotlib and Seaborn, and saves each as a PNG file in the `charts/` folder.

Charts created:
1. Horizontal bar — Top 10 products
2. Exploded pie — Category sales distribution
3. Line + fill — Monthly sales trend
4. Heatmap — Correlation matrix
5. Count plot — Orders by region
6. Histogram — Sales distribution with mean line
7. Grouped bar — Category sales per customer segment

**Why it is used:**
Humans process visuals 60,000x faster than text. Charts communicate insights instantly to managers, clients, and stakeholders.

**Beginner explanation:**
You could print all numbers in a table and nobody would care. But show them a chart and everyone immediately understands the story. Visualization is how data science becomes business decision-making.

**Interview explanation:**
"I used `seaborn.set_theme()` for consistent professional styling across all charts. I applied `FuncFormatter` for currency-formatted axes, used `fill_between()` for visual depth on trend lines, and added data labels on bars using `ax.annotate()`. All charts were saved at 120 DPI for report-quality resolution."

---

### `sql/queries.sql`

**What it does:**
Contains 10 well-commented SQL queries covering: overall revenue summary, top products ranking, monthly trend using `DATE_FORMAT()`, region comparison with percentage of total, category drill-down, top customers, segment analysis, state-wise ranking, shipping mode stats, and year-over-year growth.

**Why it is used:**
MySQL is the industry standard for storing and querying structured data. Every data analyst role requires SQL. These queries show you can answer business questions using database-level operations.

**Beginner explanation:**
SQL is like asking questions to a database in a language it understands. Instead of loading the whole CSV into Python, you ask the database directly: "Give me the top 10 customers sorted by what they spent."

**Interview explanation:**
"I wrote optimized SQL queries using aggregation functions (`SUM`, `AVG`, `COUNT`), `GROUP BY` with multiple columns, `ORDER BY` for ranking, `LIMIT` for top-N queries, `DATE_FORMAT()` for time-series grouping, and a scalar subquery to calculate percentage of total revenue per region."

---

### `src/ai_insights.py`

**What it does:**
Reads analysis outputs and applies rule-based if-else logic to generate 15+ business recommendations across 5 modules: Region Performance, Category Strategy, Monthly Trend Alerts, Customer Segment Strategy, and Business Health Scoring. Saves all insights to `data/ai_insights.csv`.

**Why it is used:**
This shows that "AI" doesn't always mean deep learning. Rule-based systems are used extensively in real business intelligence tools. This module makes the project stand out by generating actionable recommendations automatically.

**Beginner explanation:**
It's like a doctor using a checklist: "If blood pressure > 140, flag as high. If below 90, flag as low." Our system does the same for sales data: "If region sales > $500K, recommend expansion. If < $150K, recommend promotions."

**Interview explanation:**
"I implemented a rule-based inference engine — a deterministic AI approach that applies domain-specific thresholds to flag high/low performers, detect growth/decline trends using `pct_change()`, and compute a weighted health score. This demonstrates understanding of business logic layer design without dependency on external APIs or ML models."

---

### `src/report_generator.py`

**What it does:**
Uses `openpyxl` to create a professional 7-sheet Excel workbook with: styled headers, KPI tiles, alternating row colors, colored MoM growth indicators, embedded PNG charts, sub-category tables, and an AI insights sheet. Saves as `reports/sales_report.xlsx`.

**Why it is used:**
Excel reports are the universal language of business. Managers, finance teams, and clients all want Excel. Automating Excel generation saves hours of manual work and ensures consistency.

**Beginner explanation:**
Instead of manually copying data into Excel and formatting it, this script does it automatically — exact same result every time, in under 1 second.

**Interview explanation:**
"I used `openpyxl` to programmatically create a multi-sheet workbook with enterprise-quality formatting — `PatternFill` for conditional row coloring, `Font` for typography hierarchy, `Border` for cell framing, `Alignment` for layout control, `XLImage` to embed charts, and `merge_cells()` for spanning headers. The report is fully automated and reproducible."

---

## Key Business Insights from This Dataset

| Metric | Value |
|--------|-------|
| Total Revenue | $2,261,537 |
| Total Orders | 4,922 |
| Unique Customers | 793 |
| Top Region | West ($710,220) |
| Top Category | Technology (36.6%) |
| Top Customer Segment | Consumer ($1,148,061) |
| Best Month | November 2018 ($117,938) |
| Business Health Score | 100/100 — Grade A+ |

---

## Interview Questions & Answers

**Q1. What is the difference between `loc` and `iloc` in Pandas?**

`loc` selects rows and columns by **label** (column name or index name). `iloc` selects by **integer position** (0, 1, 2...). Example: `df.loc[0, 'Sales']` vs `df.iloc[0, -1]`.

---

**Q2. How did you handle missing values in this project?**

The dataset had 11 missing `Postal Code` values. Since Postal Code is not a key analysis metric, I filled them with 0 using `fillna(0)` to preserve those rows. For `Sales`, I would drop rows (`dropna(subset=['Sales'])`) since it's our primary metric.

---

**Q3. What is `groupby()` and why did you use it?**

`groupby()` splits the DataFrame into groups based on one or more columns, then applies an aggregation function. Example: `df.groupby('Region')['Sales'].sum()` gives total sales per region. It's equivalent to SQL's `GROUP BY`.

---

**Q4. What is the difference between Matplotlib and Seaborn?**

Matplotlib is the base library — gives full control but requires more code. Seaborn is built on top of Matplotlib — easier to use, better default styles, and includes statistical charts like heatmaps, violin plots, and count plots. I used both: Seaborn for styling, Matplotlib for custom annotations.

---

**Q5. What does `parse_dates` do in `pd.read_csv()`?**

It tells Pandas to automatically convert specified columns from string format to Python `datetime` objects. Without it, date columns stay as strings and you can't do date arithmetic like calculating the number of days between two dates.

---

**Q6. What is ETL and how does it apply here?**

ETL = Extract, Transform, Load.
- **Extract**: `pd.read_csv('train.csv')` — load raw data
- **Transform**: `clean_data.py` — fix types, fill nulls, remove duplicates, engineer features
- **Load**: `df.to_csv('cleaned_sales.csv')` or `setup_db.py` for MySQL

---

**Q7. How does your "AI" work without any AI library?**

It uses a rule-based expert system — a series of if-else conditions based on business thresholds (e.g., sales > $500K = high performer). This is called deterministic AI or a decision tree without training. Real production BI tools like Tableau Alerts and Google Looker use similar threshold-based logic.

---

**Q8. Why did you use openpyxl instead of pandas to_excel?**

`pandas.to_excel()` exports raw data without any formatting. `openpyxl` gives full control over cell colors, fonts, borders, row heights, column widths, embedded images, and merged cells — everything needed for a professional business report.

---

**Q9. What is `pct_change()` and where did you use it?**

`pct_change()` calculates the percentage change between consecutive rows. I used it in `ai_insights.py` to compute month-over-month sales growth: `monthly_df['Sales'].pct_change()`. If the result is > 0.20 (20%), it triggers a "Growth Alert".

---

**Q10. What SQL concepts did you use in this project?**

`SELECT`, `FROM`, `WHERE`, `GROUP BY`, `ORDER BY`, `LIMIT`, `HAVING`, aggregate functions (`SUM`, `AVG`, `COUNT`, `MAX`, `MIN`), `DATE_FORMAT()` for date grouping, `DATEDIFF()` for date difference, scalar subqueries for percentage calculations, and `DISTINCT` for counting unique values.

---

## Requirements

```
pandas==2.1.0
numpy==1.24.3
matplotlib==3.7.2
seaborn==0.12.2
openpyxl==3.1.2
mysql-connector-python==8.1.0
```

Install with:
```bash
pip install -r requirements.txt
```

---

## Author

**B.Tech Student Project**
AI-Powered Retail Sales Intelligence System
Built using: Python | Pandas | NumPy | MySQL | Excel | Matplotlib | Seaborn

---

*This project is designed to be simple, readable, and resume-ready. Every line of code has comments explaining what it does and why.*
