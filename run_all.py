# ============================================================
# FILE: run_all.py
# PURPOSE: Run the entire project pipeline in ONE command
# Just run:  python run_all.py
# ============================================================

import subprocess   # To run other Python scripts
import sys          # To get current Python interpreter path
import time         # To measure time taken

print("=" * 65)
print("   AI-POWERED RETAIL SALES INTELLIGENCE SYSTEM")
print("   Full Pipeline Runner")
print("=" * 65)

# List of scripts to run in order
# Each entry: (script path, description)
PIPELINE = [
    ("src/clean_data.py",        "Step 1: Data Cleaning"),
    ("src/analysis.py",          "Step 2: Business Analysis"),
    ("src/visualization.py",     "Step 3: Chart Generation"),
    ("src/ai_insights.py",       "Step 4: AI Insights Engine"),
    ("src/report_generator.py",  "Step 5: Excel Report Generator"),
]

start_total = time.time()
all_passed  = True

for script_path, description in PIPELINE:
    print(f"\n{'─'*65}")
    print(f"  ▶  {description}")
    print(f"{'─'*65}")

    t0     = time.time()
    result = subprocess.run(
        [sys.executable, script_path],  # sys.executable = current python
        capture_output=False            # Print output directly to screen
    )
    elapsed = time.time() - t0

    if result.returncode == 0:
        print(f"  ✅  Completed in {elapsed:.1f}s")
    else:
        print(f"  ❌  FAILED (exit code {result.returncode})")
        all_passed = False
        break   # Stop pipeline if any step fails

total_time = time.time() - start_total
print(f"\n{'='*65}")
if all_passed:
    print(f"  🎉  ALL STEPS COMPLETED SUCCESSFULLY in {total_time:.1f}s")
    print()
    print("  OUTPUT FILES:")
    print("    📁 data/cleaned_sales.csv     — Cleaned dataset")
    print("    📁 data/*.csv                 — Analysis result CSVs")
    print("    📁 charts/*.png               — 7 visualization charts")
    print("    📁 reports/sales_report.xlsx  — Final Excel report")
    print("    📁 data/ai_insights.csv       — AI recommendations")
else:
    print("  ❌  PIPELINE FAILED — Check error above and re-run")
print("="*65)
