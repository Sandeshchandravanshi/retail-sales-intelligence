# ============================================================
# FILE: src/report_generator.py
# PURPOSE: Generate a professional Excel report with multiple
#          sheets — Summary, Top Products, Region Analysis,
#          Category Analysis, AI Insights, and embedded charts
# STEP 5 (final step) — run AFTER all other scripts
# ============================================================

import pandas as pd
import numpy as np
import os
from openpyxl import Workbook                           # Create Excel files
from openpyxl.styles import (
    Font, PatternFill, Alignment,
    Border, Side                                        # Styling tools
)
from openpyxl.utils import get_column_letter            # Convert col number → letter
from openpyxl.drawing.image import Image as XLImage    # Insert images into Excel

# ── Paths ──────────────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR    = os.path.join(BASE_DIR, "data")
CHARTS_DIR  = os.path.join(BASE_DIR, "charts")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
REPORT_PATH = os.path.join(REPORTS_DIR, "sales_report.xlsx")

print("=" * 60)
print("  📊 Generating Professional Sales Report (Excel)")
print("=" * 60)

# ── Load all data ──────────────────────────────────────────
df           = pd.read_csv(os.path.join(DATA_DIR, "cleaned_sales.csv"))
top10        = pd.read_csv(os.path.join(DATA_DIR, "top10_products.csv"))
region_df    = pd.read_csv(os.path.join(DATA_DIR, "region_sales.csv"))
category_df  = pd.read_csv(os.path.join(DATA_DIR, "category_sales.csv"))
segment_df   = pd.read_csv(os.path.join(DATA_DIR, "segment_analysis.csv"))
monthly_df   = pd.read_csv(os.path.join(DATA_DIR, "monthly_sales.csv"))
insights_df  = pd.read_csv(os.path.join(DATA_DIR, "ai_insights.csv"))

# ── Color Palette (hex codes for openpyxl) ────────────────
COLOR_HEADER   = "1F4E79"   # Dark navy blue  → header background
COLOR_SUBHEAD  = "2E75B6"   # Medium blue     → sub-header
COLOR_ALT_ROW  = "DEEAF1"   # Light blue      → alternating row tint
COLOR_ACCENT   = "ED7D31"   # Orange          → KPI highlight
COLOR_GREEN    = "70AD47"   # Green           → positive values
COLOR_WHITE    = "FFFFFF"
COLOR_TITLE_BG = "1F4E79"

def make_border():
    """Helper: thin black border on all 4 sides of a cell."""
    side = Side(style="thin", color="BFBFBF")
    return Border(left=side, right=side, top=side, bottom=side)

def style_header_cell(cell, text, bg_color=COLOR_HEADER, font_size=11):
    """Apply header styling: bold white text on dark background."""
    cell.value = text
    cell.font  = Font(bold=True, color=COLOR_WHITE, size=font_size)
    cell.fill  = PatternFill("solid", fgColor=bg_color)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = make_border()

def style_data_cell(cell, value, row_num, align="center"):
    """Apply alternating row color and border to data cells."""
    cell.value = value
    # Even rows get a light blue tint, odd rows stay white
    cell.fill  = PatternFill("solid", fgColor=COLOR_ALT_ROW if row_num % 2 == 0 else COLOR_WHITE)
    cell.alignment = Alignment(horizontal=align, vertical="center")
    cell.border = make_border()

def set_column_widths(ws, widths: dict):
    """Set column widths. widths = {'A': 20, 'B': 15, ...}"""
    for col_letter, width in widths.items():
        ws.column_dimensions[col_letter].width = width

# ════════════════════════════════════════════════════════════
# Create Workbook
# ════════════════════════════════════════════════════════════
wb = Workbook()
wb.remove(wb.active)   # Remove default empty sheet

# ════════════════════════════════════════════════════════════
# SHEET 1: EXECUTIVE SUMMARY
# ════════════════════════════════════════════════════════════
print("\n📋 Creating Sheet 1: Executive Summary...")

ws1 = wb.create_sheet("Executive Summary")
ws1.sheet_view.showGridLines = False   # Cleaner look without grid

# ── Title banner ───────────────────────────────────────────
ws1.merge_cells("A1:F1")
title_cell = ws1["A1"]
title_cell.value = "AI-POWERED RETAIL SALES INTELLIGENCE SYSTEM"
title_cell.font  = Font(bold=True, size=16, color=COLOR_WHITE)
title_cell.fill  = PatternFill("solid", fgColor=COLOR_TITLE_BG)
title_cell.alignment = Alignment(horizontal="center", vertical="center")
ws1.row_dimensions[1].height = 35

ws1.merge_cells("A2:F2")
sub_cell = ws1["A2"]
sub_cell.value = "Executive Sales Performance Dashboard"
sub_cell.font  = Font(italic=True, size=11, color="404040")
sub_cell.alignment = Alignment(horizontal="center")
ws1.row_dimensions[2].height = 20

# ── KPI Section header ─────────────────────────────────────
ws1.merge_cells("A4:F4")
kpi_hdr = ws1["A4"]
kpi_hdr.value = "KEY PERFORMANCE INDICATORS"
kpi_hdr.font  = Font(bold=True, size=12, color=COLOR_WHITE)
kpi_hdr.fill  = PatternFill("solid", fgColor=COLOR_SUBHEAD)
kpi_hdr.alignment = Alignment(horizontal="center", vertical="center")
ws1.row_dimensions[4].height = 22

# ── KPI values ─────────────────────────────────────────────
total_revenue    = df["Sales"].sum()
total_orders     = df["Order ID"].nunique()
unique_customers = df["Customer ID"].nunique()
unique_products  = df["Product ID"].nunique()
avg_order_value  = df["Sales"].mean()
best_region      = region_df.iloc[0]["Region"]
best_region_rev  = region_df.iloc[0]["Total Sales"]
top_category     = category_df.iloc[0]["Category"]

kpis = [
    ("Total Revenue",    f"${total_revenue:,.2f}",       COLOR_ACCENT),
    ("Total Orders",     f"{total_orders:,}",             COLOR_SUBHEAD),
    ("Unique Customers", f"{unique_customers:,}",         COLOR_SUBHEAD),
    ("Unique Products",  f"{unique_products:,}",          COLOR_SUBHEAD),
    ("Avg Order Value",  f"${avg_order_value:,.2f}",      COLOR_GREEN),
    ("Top Region",       f"{best_region} (${best_region_rev:,.0f})", COLOR_GREEN),
]

for i, (label, value, color) in enumerate(kpis):
    col = i + 1
    col_letter = get_column_letter(col)

    # Label row
    label_cell = ws1.cell(row=5, column=col)
    label_cell.value = label
    label_cell.font  = Font(bold=True, size=10, color=COLOR_WHITE)
    label_cell.fill  = PatternFill("solid", fgColor=color)
    label_cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    label_cell.border = make_border()
    ws1.row_dimensions[5].height = 25

    # Value row
    val_cell = ws1.cell(row=6, column=col)
    val_cell.value = value
    val_cell.font  = Font(bold=True, size=12, color="1F1F1F")
    val_cell.fill  = PatternFill("solid", fgColor=COLOR_ALT_ROW)
    val_cell.alignment = Alignment(horizontal="center", vertical="center")
    val_cell.border = make_border()
    ws1.row_dimensions[6].height = 28

set_column_widths(ws1, {
    "A": 22, "B": 20, "C": 22, "D": 20, "E": 22, "F": 30
})

# ── Category & Segment quick summary ──────────────────────
ws1.merge_cells("A8:C8")
style_header_cell(ws1["A8"], "Category Performance", COLOR_SUBHEAD, 11)

headers_cat = ["Category", "Total Sales ($)", "% Share"]
for j, h in enumerate(headers_cat):
    style_header_cell(ws1.cell(row=9, column=j+1), h)

for r_idx, row in category_df.iterrows():
    for j, val in enumerate([row["Category"],
                              f"${row['Total Sales']:,.2f}",
                              f"{row['% Share']:.1f}%"]):
        style_data_cell(ws1.cell(row=10+r_idx, column=j+1), val, r_idx)

ws1.merge_cells("D8:F8")
style_header_cell(ws1["D8"], "Segment Performance", COLOR_SUBHEAD, 11)

headers_seg = ["Segment", "Total Sales ($)", "Avg Sale ($)"]
for j, h in enumerate(headers_seg):
    style_header_cell(ws1.cell(row=9, column=j+4), h)

for r_idx, row in segment_df.iterrows():
    for j, val in enumerate([row["Segment"],
                              f"${row['Total_Sales']:,.2f}",
                              f"${row['Avg_Sale']:,.2f}"]):
        style_data_cell(ws1.cell(row=10+r_idx, column=j+4), val, r_idx)

print("   ✅ Sheet 1 done")

# ════════════════════════════════════════════════════════════
# SHEET 2: TOP 10 PRODUCTS
# ════════════════════════════════════════════════════════════
print("📋 Creating Sheet 2: Top 10 Products...")

ws2 = wb.create_sheet("Top 10 Products")
ws2.sheet_view.showGridLines = False

ws2.merge_cells("A1:D1")
hdr = ws2["A1"]
hdr.value = "TOP 10 PRODUCTS BY SALES REVENUE"
hdr.font  = Font(bold=True, size=14, color=COLOR_WHITE)
hdr.fill  = PatternFill("solid", fgColor=COLOR_HEADER)
hdr.alignment = Alignment(horizontal="center", vertical="center")
ws2.row_dimensions[1].height = 30

# Column headers
col_headers = ["Rank", "Product Name", "Total Sales ($)", "Times Ordered"]
for j, h in enumerate(col_headers):
    style_header_cell(ws2.cell(row=2, column=j+1), h)

ws2.row_dimensions[2].height = 22

# Count order frequency for each top product
order_counts = df.groupby("Product Name").size().reset_index(name="count")

for r_idx, row in top10.iterrows():
    count = order_counts[order_counts["Product Name"] == row["Product Name"]]["count"]
    count_val = int(count.values[0]) if len(count) > 0 else 0

    row_data = [
        r_idx + 1,                            # Rank
        row["Product Name"],                  # Product name
        f"${row['Total Sales']:,.2f}",         # Formatted sales
        count_val                             # How many times sold
    ]
    for j, val in enumerate(row_data):
        cell = ws2.cell(row=r_idx+3, column=j+1)
        align = "left" if j == 1 else "center"
        style_data_cell(cell, val, r_idx, align)

    # Highlight rank 1 in gold
    if r_idx == 0:
        for j in range(4):
            ws2.cell(row=3, column=j+1).fill = PatternFill("solid", fgColor="FFD966")

set_column_widths(ws2, {"A": 8, "B": 55, "C": 18, "D": 16})

# Embed the top products chart
chart_path = os.path.join(CHARTS_DIR, "top10_products.png")
if os.path.exists(chart_path):
    img = XLImage(chart_path)
    img.width  = 650
    img.height = 370
    ws2.add_image(img, "A14")

print("   ✅ Sheet 2 done")

# ════════════════════════════════════════════════════════════
# SHEET 3: REGIONAL ANALYSIS
# ════════════════════════════════════════════════════════════
print("📋 Creating Sheet 3: Regional Analysis...")

ws3 = wb.create_sheet("Regional Analysis")
ws3.sheet_view.showGridLines = False

ws3.merge_cells("A1:E1")
hdr3 = ws3["A1"]
hdr3.value = "REGION-WISE SALES PERFORMANCE"
hdr3.font  = Font(bold=True, size=14, color=COLOR_WHITE)
hdr3.fill  = PatternFill("solid", fgColor=COLOR_HEADER)
hdr3.alignment = Alignment(horizontal="center", vertical="center")
ws3.row_dimensions[1].height = 30

reg_headers = ["Region", "Total Sales ($)", "Avg Sale ($)", "No. of Orders", "% of Total Revenue"]
for j, h in enumerate(reg_headers):
    style_header_cell(ws3.cell(row=2, column=j+1), h)

total_rev = region_df["Total Sales"].sum()
for r_idx, row in region_df.iterrows():
    pct = (row["Total Sales"] / total_rev) * 100
    row_data = [
        row["Region"],
        f"${row['Total Sales']:,.2f}",
        f"${row['Avg Sale']:,.2f}",
        f"{row['No. of Orders']:,}",
        f"{pct:.1f}%"
    ]
    for j, val in enumerate(row_data):
        style_data_cell(ws3.cell(row=r_idx+3, column=j+1), val, r_idx)

set_column_widths(ws3, {"A": 15, "B": 20, "C": 18, "D": 18, "E": 22})

# Embed region countplot chart
chart_path3 = os.path.join(CHARTS_DIR, "region_orders_countplot.png")
if os.path.exists(chart_path3):
    img3 = XLImage(chart_path3)
    img3.width  = 500
    img3.height = 320
    ws3.add_image(img3, "A10")

print("   ✅ Sheet 3 done")

# ════════════════════════════════════════════════════════════
# SHEET 4: CATEGORY ANALYSIS
# ════════════════════════════════════════════════════════════
print("📋 Creating Sheet 4: Category Analysis...")

ws4 = wb.create_sheet("Category Analysis")
ws4.sheet_view.showGridLines = False

ws4.merge_cells("A1:E1")
hdr4 = ws4["A1"]
hdr4.value = "PRODUCT CATEGORY ANALYSIS"
hdr4.font  = Font(bold=True, size=14, color=COLOR_WHITE)
hdr4.fill  = PatternFill("solid", fgColor=COLOR_HEADER)
hdr4.alignment = Alignment(horizontal="center", vertical="center")
ws4.row_dimensions[1].height = 30

cat_headers = ["Category", "Total Sales ($)", "No. of Orders", "Avg Sale ($)", "% Share"]
for j, h in enumerate(cat_headers):
    style_header_cell(ws4.cell(row=2, column=j+1), h)

for r_idx, row in category_df.iterrows():
    row_data = [
        row["Category"],
        f"${row['Total Sales']:,.2f}",
        f"{row['No. of Orders']:,}",
        f"${row['Avg Sale']:,.2f}",
        f"{row['% Share']:.1f}%"
    ]
    for j, val in enumerate(row_data):
        style_data_cell(ws4.cell(row=r_idx+3, column=j+1), val, r_idx)

set_column_widths(ws4, {"A": 20, "B": 20, "C": 18, "D": 18, "E": 12})

# Sub-category breakdown
ws4.merge_cells("A8:E8")
sub_hdr = ws4["A8"]
sub_hdr.value = "SUB-CATEGORY BREAKDOWN"
sub_hdr.font  = Font(bold=True, size=12, color=COLOR_WHITE)
sub_hdr.fill  = PatternFill("solid", fgColor=COLOR_SUBHEAD)
sub_hdr.alignment = Alignment(horizontal="center")

subcat_df = pd.read_csv(os.path.join(DATA_DIR, "subcategory_sales.csv"))
sub_col_hdrs = ["Category", "Sub-Category", "Total Sales ($)", "", ""]
for j, h in enumerate(sub_col_hdrs[:3]):
    style_header_cell(ws4.cell(row=9, column=j+1), h)

for r_idx, row in subcat_df.iterrows():
    row_data = [row["Category"], row["Sub-Category"], f"${row['Sales']:,.2f}"]
    for j, val in enumerate(row_data):
        style_data_cell(ws4.cell(row=r_idx+10, column=j+1), val, r_idx)

# Embed pie chart
pie_path = os.path.join(CHARTS_DIR, "category_sales_pie.png")
if os.path.exists(pie_path):
    pie_img = XLImage(pie_path)
    pie_img.width  = 420
    pie_img.height = 400
    ws4.add_image(pie_img, "D8")

print("   ✅ Sheet 4 done")

# ════════════════════════════════════════════════════════════
# SHEET 5: MONTHLY TREND
# ════════════════════════════════════════════════════════════
print("📋 Creating Sheet 5: Monthly Sales Trend...")

ws5 = wb.create_sheet("Monthly Trend")
ws5.sheet_view.showGridLines = False

ws5.merge_cells("A1:C1")
hdr5 = ws5["A1"]
hdr5.value = "MONTHLY SALES TREND"
hdr5.font  = Font(bold=True, size=14, color=COLOR_WHITE)
hdr5.fill  = PatternFill("solid", fgColor=COLOR_HEADER)
hdr5.alignment = Alignment(horizontal="center", vertical="center")
ws5.row_dimensions[1].height = 30

trend_headers = ["Year-Month", "Total Sales ($)", "MoM Change"]
for j, h in enumerate(trend_headers):
    style_header_cell(ws5.cell(row=2, column=j+1), h)

monthly_df["Sales"] = pd.to_numeric(monthly_df["Sales"], errors="coerce")
monthly_df["MoM"]   = monthly_df["Sales"].pct_change() * 100

for r_idx, row in monthly_df.iterrows():
    mom = row["MoM"]
    mom_str = f"{mom:+.1f}%" if pd.notna(mom) else "—"

    row_data = [row["Year-Month"], f"${row['Sales']:,.2f}", mom_str]
    for j, val in enumerate(row_data):
        cell = ws5.cell(row=r_idx+3, column=j+1)
        style_data_cell(cell, val, r_idx)

    # Color-code MoM column: green=growth, red=decline
    mom_cell = ws5.cell(row=r_idx+3, column=3)
    if pd.notna(mom):
        if mom > 0:
            mom_cell.font = Font(color="375623", bold=True)
        elif mom < 0:
            mom_cell.font = Font(color="9C0006", bold=True)

set_column_widths(ws5, {"A": 16, "B": 20, "C": 16})

# Embed monthly trend line chart
trend_path = os.path.join(CHARTS_DIR, "monthly_sales_trend.png")
if os.path.exists(trend_path):
    trend_img = XLImage(trend_path)
    trend_img.width  = 720
    trend_img.height = 300
    ws5.add_image(trend_img, "E2")

print("   ✅ Sheet 5 done")

# ════════════════════════════════════════════════════════════
# SHEET 6: AI INSIGHTS
# ════════════════════════════════════════════════════════════
print("📋 Creating Sheet 6: AI Insights...")

ws6 = wb.create_sheet("AI Insights")
ws6.sheet_view.showGridLines = False

ws6.merge_cells("A1:C1")
hdr6 = ws6["A1"]
hdr6.value = "AI-GENERATED BUSINESS INSIGHTS & RECOMMENDATIONS"
hdr6.font  = Font(bold=True, size=13, color=COLOR_WHITE)
hdr6.fill  = PatternFill("solid", fgColor=COLOR_HEADER)
hdr6.alignment = Alignment(horizontal="center", vertical="center")
ws6.row_dimensions[1].height = 30

ins_headers = ["#", "Insight Type", "Recommendation"]
for j, h in enumerate(ins_headers):
    style_header_cell(ws6.cell(row=2, column=j+1), h, COLOR_SUBHEAD)

for r_idx, row in insights_df.iterrows():
    style_data_cell(ws6.cell(row=r_idx+3, column=1), r_idx+1, r_idx)
    style_data_cell(ws6.cell(row=r_idx+3, column=2), row["Type"], r_idx)
    cell = ws6.cell(row=r_idx+3, column=3)
    style_data_cell(cell, row["Insight"], r_idx, "left")
    cell.alignment = Alignment(wrap_text=True, vertical="center")
    ws6.row_dimensions[r_idx+3].height = 40

set_column_widths(ws6, {"A": 6, "B": 18, "C": 90})

print("   ✅ Sheet 6 done")

# ════════════════════════════════════════════════════════════
# SHEET 7: CHARTS GALLERY
# ════════════════════════════════════════════════════════════
print("📋 Creating Sheet 7: Charts Gallery...")

ws7 = wb.create_sheet("Charts Gallery")
ws7.sheet_view.showGridLines = False

ws7.merge_cells("A1:M1")
gal_hdr = ws7["A1"]
gal_hdr.value = "SALES ANALYTICS CHARTS GALLERY"
gal_hdr.font  = Font(bold=True, size=14, color=COLOR_WHITE)
gal_hdr.fill  = PatternFill("solid", fgColor=COLOR_HEADER)
gal_hdr.alignment = Alignment(horizontal="center", vertical="center")
ws7.row_dimensions[1].height = 30

# Place 4 charts in a 2x2 grid layout
chart_layout = [
    ("correlation_heatmap.png",    "A3",  380, 280),
    ("sales_distribution.png",     "J3",  520, 280),
    ("segment_category_sales.png", "A24", 520, 310),
    ("monthly_sales_trend.png",    "J24", 720, 310),
]

for fname, anchor, w, h in chart_layout:
    fpath = os.path.join(CHARTS_DIR, fname)
    if os.path.exists(fpath):
        cimg = XLImage(fpath)
        cimg.width  = w
        cimg.height = h
        ws7.add_image(cimg, anchor)

print("   ✅ Sheet 7 done")

# ── Save the workbook ──────────────────────────────────────
wb.save(REPORT_PATH)

print("\n" + "=" * 60)
print(f"✅ Sales report saved to: reports/sales_report.xlsx")
print("   Sheets created:")
print("     1. Executive Summary  (KPIs + Category + Segment)")
print("     2. Top 10 Products    (with embedded chart)")
print("     3. Regional Analysis  (with embedded chart)")
print("     4. Category Analysis  (with pie chart)")
print("     5. Monthly Trend      (with line chart)")
print("     6. AI Insights        (all recommendations)")
print("     7. Charts Gallery     (full visual overview)")
print("=" * 60)
