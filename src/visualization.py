# ============================================================
# FILE: src/visualization.py
# PURPOSE: Generate and save all charts to the charts/ folder
# STEP 3 of the pipeline - run AFTER analysis.py
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt    # Core plotting library
import matplotlib.ticker as mtick  # For formatting axis labels
import seaborn as sns              # Built on matplotlib – prettier charts
import os

# ── Setup ──────────────────────────────────────────────────
print("=" * 55)
print("  AI-Powered Retail Sales Intelligence - Charts")
print("=" * 55)

BASE_DIR      = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR      = os.path.join(BASE_DIR, "data")
CHARTS_DIR    = os.path.join(BASE_DIR, "charts")

# Read cleaned data
df = pd.read_csv(
    os.path.join(DATA_DIR, "cleaned_sales.csv"),
    parse_dates=["Order Date", "Ship Date"]
)

# Seaborn style makes all charts look professional with one line
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.dpi"] = 120          # High resolution images
plt.rcParams["font.family"] = "DejaVu Sans"

# ── Chart 1: Bar Chart – Top 10 Products ──────────────────
print("\n📊 Creating Chart 1: Top 10 Products by Sales...")

top10 = pd.read_csv(os.path.join(DATA_DIR, "top10_products.csv"))

fig, ax = plt.subplots(figsize=(12, 7))

# Horizontal bar chart so long product names don't overlap
bars = ax.barh(
    top10["Product Name"][::-1],      # Reverse so highest is at top
    top10["Total Sales"][::-1],
    color=sns.color_palette("Blues_r", 10)  # Gradient of blues
)

# Add value labels at end of each bar
for bar, val in zip(bars, top10["Total Sales"][::-1]):
    ax.text(
        bar.get_width() + 200,          # Small offset from bar end
        bar.get_y() + bar.get_height() / 2,
        f"${val:,.0f}",
        va="center", fontsize=9
    )

ax.set_xlabel("Total Sales ($)", fontsize=12)
ax.set_title("🏆 Top 10 Products by Sales", fontsize=15, fontweight="bold", pad=15)
ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "top10_products.png"))
plt.close()
print("   ✅ Saved: charts/top10_products.png")

# ── Chart 2: Pie Chart – Category-wise Sales ──────────────
print("📊 Creating Chart 2: Category-wise Sales Distribution...")

cat_sales = pd.read_csv(os.path.join(DATA_DIR, "category_sales.csv"))

fig, ax = plt.subplots(figsize=(8, 8))
colors  = ["#4e79a7", "#f28e2b", "#59a14f"]   # Distinct colors

wedges, texts, autotexts = ax.pie(
    cat_sales["Total Sales"],
    labels    = cat_sales["Category"],
    autopct   = "%1.1f%%",             # Show percentages on wedges
    startangle= 140,                   # Rotate so first slice at top
    colors    = colors,
    explode   = [0.04] * len(cat_sales),  # Slight separation between slices
    shadow    = True
)

# Make labels bold and readable
for text in texts:
    text.set_fontsize(13)
for autotext in autotexts:
    autotext.set_fontsize(11)
    autotext.set_fontweight("bold")

ax.set_title("📦 Category-wise Sales Distribution", fontsize=15, fontweight="bold", pad=20)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "category_sales_pie.png"))
plt.close()
print("   ✅ Saved: charts/category_sales_pie.png")

# ── Chart 3: Line Chart – Monthly Sales Trend ─────────────
print("📊 Creating Chart 3: Monthly Sales Trend...")

monthly = pd.read_csv(os.path.join(DATA_DIR, "monthly_sales.csv"))

fig, ax = plt.subplots(figsize=(14, 5))

ax.plot(
    monthly["Year-Month"],
    monthly["Sales"],
    color="steelblue", linewidth=2.5, marker="o", markersize=4
)

# Shade area under the line for visual depth
ax.fill_between(monthly["Year-Month"], monthly["Sales"], alpha=0.15, color="steelblue")

# Show every 3rd x-tick to avoid crowding
tick_positions = range(0, len(monthly), 3)
ax.set_xticks([monthly["Year-Month"].iloc[i] for i in tick_positions])
plt.xticks(rotation=45, ha="right", fontsize=8)

ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel("Total Sales ($)", fontsize=11)
ax.set_title("📈 Monthly Sales Trend", fontsize=15, fontweight="bold", pad=15)
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "monthly_sales_trend.png"))
plt.close()
print("   ✅ Saved: charts/monthly_sales_trend.png")

# ── Chart 4: Heatmap – Correlation Matrix ─────────────────
print("📊 Creating Chart 4: Correlation Heatmap...")

# Select only numeric columns for correlation
numeric_df = df[["Sales", "Shipping Days", "Postal Code", "Row ID"]].copy()
numeric_df["Postal Code"] = pd.to_numeric(numeric_df["Postal Code"], errors="coerce")

corr_matrix = numeric_df.corr()   # Compute correlation (−1 to +1)

fig, ax = plt.subplots(figsize=(7, 5))
sns.heatmap(
    corr_matrix,
    annot    = True,          # Show numbers in cells
    fmt      = ".2f",         # 2 decimal places
    cmap     = "coolwarm",    # Red=positive, Blue=negative correlation
    linewidths= 0.5,
    ax       = ax
)
ax.set_title("🔥 Correlation Heatmap (Numeric Columns)", fontsize=13, fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "correlation_heatmap.png"))
plt.close()
print("   ✅ Saved: charts/correlation_heatmap.png")

# ── Chart 5: Count Plot – Orders by Region ────────────────
print("📊 Creating Chart 5: Region-wise Order Count...")

fig, ax = plt.subplots(figsize=(8, 5))
region_order = df["Region"].value_counts().index   # Sort by frequency

sns.countplot(
    data    = df,
    x       = "Region",
    hue     = "Region",             # Required in newer seaborn versions
    order   = region_order,         # Most orders first
    palette = "Set2",
    legend  = False,
    ax      = ax
)

# Annotate bar heights
for p in ax.patches:
    ax.annotate(
        f"{int(p.get_height()):,}",
        (p.get_x() + p.get_width() / 2, p.get_height() + 30),
        ha="center", fontsize=10, fontweight="bold"
    )

ax.set_xlabel("Region", fontsize=12)
ax.set_ylabel("Number of Orders", fontsize=12)
ax.set_title("🗺️ Number of Orders by Region", fontsize=15, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "region_orders_countplot.png"))
plt.close()
print("   ✅ Saved: charts/region_orders_countplot.png")

# ── Chart 6: Histogram – Sales Distribution ───────────────
print("📊 Creating Chart 6: Sales Distribution Histogram...")

fig, ax = plt.subplots(figsize=(10, 5))

# Plot only sales below 2000 (outliers skew the chart)
filtered_sales = df[df["Sales"] < 2000]["Sales"]

ax.hist(
    filtered_sales,
    bins  = 50,               # Number of buckets
    color = "teal",
    edgecolor = "white",
    alpha = 0.8
)

# Mark the mean on the histogram
mean_val = filtered_sales.mean()
ax.axvline(mean_val, color="red", linestyle="--", linewidth=2, label=f"Mean: ${mean_val:.0f}")
ax.legend(fontsize=11)

ax.set_xlabel("Sale Amount ($)", fontsize=12)
ax.set_ylabel("Frequency", fontsize=12)
ax.set_title("📉 Sales Distribution (Orders < $2,000)", fontsize=15, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "sales_distribution.png"))
plt.close()
print("   ✅ Saved: charts/sales_distribution.png")

# ── Chart 7: Grouped Bar – Category Sales per Segment ─────
print("📊 Creating Chart 7: Category Sales by Customer Segment...")

seg_cat = (
    df.groupby(["Segment", "Category"])["Sales"]
    .sum()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(10, 6))
pivot = seg_cat.pivot(index="Segment", columns="Category", values="Sales")
pivot.plot(kind="bar", ax=ax, colormap="Set1", edgecolor="white", width=0.6)

ax.set_xlabel("Customer Segment", fontsize=12)
ax.set_ylabel("Total Sales ($)", fontsize=12)
ax.set_title("👥 Category Sales by Customer Segment", fontsize=15, fontweight="bold", pad=15)
ax.legend(title="Category", fontsize=10)
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "segment_category_sales.png"))
plt.close()
print("   ✅ Saved: charts/segment_category_sales.png")

print("\n" + "=" * 55)
print("✅ All 7 charts saved to charts/ folder!")
print("=" * 55)
