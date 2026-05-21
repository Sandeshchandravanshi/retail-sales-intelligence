# ============================================================
# FILE: src/ai_insights.py
# PURPOSE: Generate business recommendations using if-else logic
# This is "AI" without any API or ML library!
# Simple rule-based intelligence — beginner-friendly
# STEP 4 of the pipeline
# ============================================================

import pandas as pd
import os

print("=" * 60)
print("  🤖 AI-Powered Business Insights Engine")
print("=" * 60)

BASE_DIR  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR  = os.path.join(BASE_DIR, "data")

# Load cleaned data and pre-computed analysis files
df = pd.read_csv(os.path.join(DATA_DIR, "cleaned_sales.csv"))
region_df   = pd.read_csv(os.path.join(DATA_DIR, "region_sales.csv"))
category_df = pd.read_csv(os.path.join(DATA_DIR, "category_sales.csv"))
segment_df  = pd.read_csv(os.path.join(DATA_DIR, "segment_analysis.csv"))
monthly_df  = pd.read_csv(os.path.join(DATA_DIR, "monthly_sales.csv"))

# ── Thresholds for our "AI" rules ─────────────────────────
HIGH_SALES_THRESHOLD  = 500_000   # Regions above this are high performers
LOW_SALES_THRESHOLD   = 150_000   # Regions below this need attention
GROWTH_ALERT          = 0.20      # 20% growth month-over-month = great!
DECLINE_ALERT         = -0.10     # -10% = warning signal

insights = []   # We'll collect all insights here

# ════════════════════════════════════════════════════════════
# MODULE 1: Region Performance Recommendations
# ════════════════════════════════════════════════════════════
print("\n📍 MODULE 1: Region Performance Analysis")
print("-" * 50)

for _, row in region_df.iterrows():
    region = row["Region"]
    sales  = row["Total Sales"]

    # Rule-based logic: if a region sells a lot → praise + suggest expansion
    if sales > HIGH_SALES_THRESHOLD:
        insight = (
            f"✅ HIGH PERFORMER: '{region}' region has strong sales "
            f"(${sales:,.0f}). Consider investing more in marketing and "
            f"inventory for this region to further boost revenue."
        )
        print(insight)
        insights.append({"Type": "Region", "Insight": insight})

    elif sales < LOW_SALES_THRESHOLD:
        insight = (
            f"⚠️  LOW PERFORMER: '{region}' region has low sales "
            f"(${sales:,.0f}). Recommend running promotional campaigns, "
            f"discounts, or improving customer reach in this area."
        )
        print(insight)
        insights.append({"Type": "Region", "Insight": insight})

    else:
        insight = (
            f"📊 MODERATE: '{region}' region is performing at average level "
            f"(${sales:,.0f}). Stable — focus on retaining existing customers."
        )
        print(insight)
        insights.append({"Type": "Region", "Insight": insight})

# ════════════════════════════════════════════════════════════
# MODULE 2: Category Recommendations
# ════════════════════════════════════════════════════════════
print("\n📦 MODULE 2: Product Category Insights")
print("-" * 50)

total_cat_sales = category_df["Total Sales"].sum()

for _, row in category_df.iterrows():
    cat   = row["Category"]
    sales = row["Total Sales"]
    share = row["% Share"]

    if share > 35:
        insight = (
            f"🌟 DOMINANT CATEGORY: '{cat}' drives {share:.1f}% of revenue "
            f"(${sales:,.0f}). This is a core product line — protect it with "
            f"priority stock, better deals, and loyalty programs."
        )
        print(insight)
        insights.append({"Type": "Category", "Insight": insight})

    elif share < 25:
        insight = (
            f"📉 LOW SHARE CATEGORY: '{cat}' contributes only {share:.1f}% "
            f"of revenue (${sales:,.0f}). Review product range — consider "
            f"bundling, promotions, or adding new sub-categories."
        )
        print(insight)
        insights.append({"Type": "Category", "Insight": insight})

    else:
        insight = (
            f"📊 STEADY CATEGORY: '{cat}' has {share:.1f}% revenue share. "
            f"Focus on improving margins or cross-selling with top category."
        )
        print(insight)
        insights.append({"Type": "Category", "Insight": insight})

# ════════════════════════════════════════════════════════════
# MODULE 3: Monthly Trend Analysis
# ════════════════════════════════════════════════════════════
print("\n📅 MODULE 3: Monthly Sales Trend Analysis")
print("-" * 50)

monthly_df["Sales"] = pd.to_numeric(monthly_df["Sales"], errors="coerce")

# Calculate month-over-month % change
monthly_df["MoM Change"] = monthly_df["Sales"].pct_change()

# Only flag significant changes in last 6 months
recent = monthly_df.tail(6).dropna(subset=["MoM Change"])

for _, row in recent.iterrows():
    month  = row["Year-Month"]
    sales  = row["Sales"]
    change = row["MoM Change"]

    if change > GROWTH_ALERT:
        insight = (
            f"🚀 GROWTH ALERT [{month}]: Sales grew by {change*100:.1f}% "
            f"to ${sales:,.0f}. This is a strong month — analyze what worked "
            f"(promotions, season, new products) and replicate it!"
        )
        print(insight)
        insights.append({"Type": "Monthly Trend", "Insight": insight})

    elif change < DECLINE_ALERT:
        insight = (
            f"🔴 DECLINE ALERT [{month}]: Sales dropped by {abs(change)*100:.1f}% "
            f"to ${sales:,.0f}. Investigate causes — stockouts, competition, "
            f"seasonality? Consider flash sales or targeted offers."
        )
        print(insight)
        insights.append({"Type": "Monthly Trend", "Insight": insight})

    else:
        print(f"  ✔️  [{month}] Sales: ${sales:,.0f} — Stable (±{change*100:.1f}%)")

# ════════════════════════════════════════════════════════════
# MODULE 4: Customer Segment Strategy
# ════════════════════════════════════════════════════════════
print("\n👥 MODULE 4: Customer Segment Strategy")
print("-" * 50)

best_segment = segment_df.iloc[0]   # Already sorted by Total Sales
for _, row in segment_df.iterrows():
    seg   = row["Segment"]
    sales = row["Total_Sales"]
    avgs  = row["Avg_Sale"]

    if seg == best_segment["Segment"]:
        insight = (
            f"👑 TOP SEGMENT: '{seg}' is your highest-value segment "
            f"(${sales:,.0f} total, avg ${avgs:,.2f}/order). "
            f"Invest in loyalty programs, premium support, and exclusive deals."
        )
    elif avgs < 200:
        insight = (
            f"💡 STRATEGY for '{seg}': Average order is low (${avgs:,.2f}). "
            f"Upsell with bundles, cross-sell complementary products, or "
            f"introduce a rewards point system to increase basket size."
        )
    else:
        insight = (
            f"📈 GROW '{seg}': Solid segment with avg order ${avgs:,.2f}. "
            f"Run targeted email campaigns and seasonal promotions to grow "
            f"both order frequency and average value."
        )
    print(insight)
    insights.append({"Type": "Segment", "Insight": insight})

# ════════════════════════════════════════════════════════════
# MODULE 5: Quick Overall Health Score
# ════════════════════════════════════════════════════════════
print("\n🏥 MODULE 5: Business Health Score")
print("-" * 50)

total_revenue   = df["Sales"].sum()
avg_order_value = df["Sales"].mean()
total_orders    = df["Order ID"].nunique()

# Rule-based health scoring
score = 0
if total_revenue > 1_000_000:
    score += 30
    print("  ✅ Revenue > $1M                    (+30 pts)")
elif total_revenue > 500_000:
    score += 20
    print("  ✅ Revenue $500K–$1M                 (+20 pts)")
else:
    score += 10

if avg_order_value > 200:
    score += 25
    print("  ✅ Avg Order Value > $200            (+25 pts)")
elif avg_order_value > 100:
    score += 15
    print("  ⚠️  Avg Order Value $100–$200         (+15 pts)")

if total_orders > 3000:
    score += 25
    print("  ✅ High Order Volume (>3000 orders)  (+25 pts)")
elif total_orders > 1000:
    score += 15
    print("  ⚠️  Medium Order Volume               (+15 pts)")

# Check if 3 or 4 regions are active (diversification)
active_regions = len(region_df)
if active_regions >= 4:
    score += 20
    print("  ✅ 4 Regions Active (Diversified)    (+20 pts)")
else:
    score += 10
    print("  ⚠️  Fewer than 4 regions active       (+10 pts)")

# Final health grade
print(f"\n  📊 Business Health Score: {score}/100")
if score >= 85:
    grade = "A+ (Excellent)"
elif score >= 70:
    grade = "A  (Good)"
elif score >= 55:
    grade = "B  (Average)"
elif score >= 40:
    grade = "C  (Needs Improvement)"
else:
    grade = "D  (Critical – Act Now!)"

print(f"  🏆 Health Grade: {grade}")

overall_insight = f"Business Health Score: {score}/100 — Grade: {grade}"
insights.append({"Type": "Health Score", "Insight": overall_insight})

# ── Save insights to CSV ───────────────────────────────────
insights_df = pd.DataFrame(insights)
insights_df.to_csv(os.path.join(DATA_DIR, "ai_insights.csv"), index=False)

print("\n" + "=" * 60)
print("✅ AI Insights generated and saved to data/ai_insights.csv")
print("=" * 60)
