import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas

# =========================
# DATASET LOADING
# =========================

print("Loading Dataset...")

df = pd.read_csv("data/marketing_campaign.csv", sep="\t")

original_rows = len(df)

print("Dataset Loaded Successfully")
print("Rows:", len(df))
print("Columns:", len(df.columns))

# =========================
# MISSING VALUES
# =========================

print("\nChecking Missing Values...")

missing_before = df.isnull().sum().sum()

# Numeric columns
numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Text columns
text_cols = df.select_dtypes(include=["object", "string"]).columns

for col in text_cols:
    df[col] = df[col].fillna("Unknown")

missing_after = df.isnull().sum().sum()

print("Missing Values Before:", missing_before)
print("Missing Values After :", missing_after)

# =========================
# DUPLICATE REMOVAL
# =========================

duplicates = df.duplicated().sum()

df = df.drop_duplicates()

print("\nDuplicates Removed:", duplicates)

# =========================
# OUTLIER DETECTION
# =========================

sales_column = "Income"

outliers_removed = 0

if sales_column in df.columns:

    Q1 = df[sales_column].quantile(0.25)
    Q3 = df[sales_column].quantile(0.75)

    IQR = Q3 - Q1

    before = len(df)

    df = df[
        (df[sales_column] >= Q1 - 1.5 * IQR)
        &
        (df[sales_column] <= Q3 + 1.5 * IQR)
    ]

    after = len(df)

    outliers_removed = before - after

print("Outliers Removed:", outliers_removed)

# =========================
# SAVE CLEAN DATA
# =========================

df.to_csv("cleaned_data.csv", index=False)

print("\nClean Dataset Saved")

# =========================
# GRAPH GENERATION
# =========================

plt.figure(figsize=(8, 5))

df["Income"].hist(bins=20)

plt.title("Income Distribution")
plt.xlabel("Income")
plt.ylabel("Frequency")

plt.savefig("graph.png")

plt.close()

print("Graph Saved")

# =========================
# PDF REPORT
# =========================

pdf = canvas.Canvas("report.pdf")

pdf.setFont("Helvetica-Bold", 16)
pdf.drawString(50, 800, "AI Data Cleaner Report")

pdf.setFont("Helvetica", 12)

pdf.drawString(50, 760, f"Original Rows: {original_rows}")
pdf.drawString(50, 730, f"Final Rows: {len(df)}")
pdf.drawString(50, 700, f"Missing Values Fixed: {missing_before}")
pdf.drawString(50, 670, f"Duplicates Removed: {duplicates}")
pdf.drawString(50, 640, f"Outliers Removed: {outliers_removed}")

pdf.save()

print("PDF Report Saved")

# =========================
# AI INSIGHTS
# =========================

avg_income = round(df["Income"].mean(), 2)

print("\nAI Insights")
print("------------------")
print(f"Average Customer Income: {avg_income}")

if avg_income > 50000:
    print("Insight: Customer base has relatively high purchasing power.")
else:
    print("Insight: Customer base has moderate purchasing power.")

# =========================
# FINAL SUMMARY
# =========================

print("\n==========================")
print("PROJECT COMPLETED")
print("==========================")

print("Files Generated:")
print("1. cleaned_data.csv")
print("2. graph.png")
print("3. report.pdf")

