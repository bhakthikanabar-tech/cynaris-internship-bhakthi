
# ============================================================
# WEEK 4 - DAY 1: STATISTICS FOR DATA ANALYSIS
# Project: EDA on Indian Business Dataset
# Dataset: cleaned_superstore.csv
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# TASK 1: LOAD AND INSPECT THE CLEANED DATASET
# ============================================================

# Get project directory
project_dir = Path(__file__).resolve().parent

# Dataset path
file_path = project_dir / "cleaned_superstore.csv"

# Load dataset using supported encoding
for encoding in ["utf-8", "utf-8-sig", "cp1252", "latin1"]:
    try:
        df = pd.read_csv(file_path, encoding=encoding)
        print("Successfully loaded using:", encoding)
        break
    except UnicodeDecodeError:
        continue
else:
    raise ValueError("Unable to read the dataset.")

# Define numerical columns
numeric_cols = ["Sales", "Quantity", "Discount", "Profit"]

# Inspect dataset
print("\n========== DATASET INFORMATION ==========")

print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst Five Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nNumerical Data Summary:")
df[numeric_cols].info()


# ============================================================
# TASK 2: DESCRIPTIVE STATISTICS
# ============================================================

statistics = pd.DataFrame({
    "Mean": df[numeric_cols].mean(),
    "Median": df[numeric_cols].median(),
    "Mode": df[numeric_cols].mode().iloc[0],
    "Variance": df[numeric_cols].var(),
    "Standard Deviation": df[numeric_cols].std()
})

print("\n========== DESCRIPTIVE STATISTICS ==========")
print(statistics.round(2))

# Save descriptive statistics
statistics.to_csv(
    project_dir / "descriptive_statistics.csv"
)

print("\nDescriptive statistics saved successfully.")


# ============================================================
# TASK 3: FREQUENCY DISTRIBUTION
# ============================================================

plt.figure(figsize=(10, 6))

plt.hist(
    df["Sales"],
    bins=30,
    edgecolor="black"
)

plt.title("Frequency Distribution of Sales")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    project_dir / "sales_frequency_distribution.png"
)

plt.show()

# Calculate skewness
sales_skewness = df["Sales"].skew()

print("\n========== SALES DISTRIBUTION ANALYSIS ==========")

print("Sales Skewness:", round(sales_skewness, 2))

if sales_skewness > 0.5:
    print("Distribution: Positively Skewed (Right-Skewed)")
elif sales_skewness < -0.5:
    print("Distribution: Negatively Skewed (Left-Skewed)")
else:
    print("Distribution: Approximately Symmetrical")


# ============================================================
# TASK 4: PERCENTILES AND QUARTILES
# ============================================================

# Calculate percentiles
percentiles = [10, 25, 50, 75, 90, 95, 99]

percentile_results = df[numeric_cols].quantile(
    [p / 100 for p in percentiles]
)

percentile_results.index = [
    f"P{p}" for p in percentiles
]

print("\n========== PERCENTILE ANALYSIS ==========")
print(percentile_results.round(2))

# Calculate quartiles
quartiles = df[numeric_cols].quantile(
    [0.25, 0.50, 0.75]
)

quartiles.index = ["Q1 (25%)", "Q2 (50%)", "Q3 (75%)"]

print("\n========== QUARTILE ANALYSIS ==========")
print(quartiles.round(2))

# Save percentile and quartile results
percentile_results.to_csv(
    project_dir / "percentile_analysis.csv"
)

quartiles.to_csv(
    project_dir / "quartile_analysis.csv"
)

print("\nPercentile and quartile results saved successfully.")


# ============================================================
# TASK 5: COMPARE DISTRIBUTIONS USING BOX PLOTS
# ============================================================

# Select two customer segments
segments = ["Consumer", "Corporate"]

consumer_sales = df[
    df["Segment"] == "Consumer"
]["Sales"]

corporate_sales = df[
    df["Segment"] == "Corporate"
]["Sales"]

# Create side-by-side box plots
plt.figure(figsize=(9, 6))

plt.boxplot(
    [consumer_sales, corporate_sales],
    labels=segments,
    patch_artist=True
)

plt.title("Sales Distribution: Consumer vs Corporate")
plt.xlabel("Customer Segment")
plt.ylabel("Sales")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    project_dir / "sales_segment_boxplot.png"
)

plt.show()

# Calculate group-wise descriptive statistics
segment_comparison = df[
    df["Segment"].isin(segments)
].groupby("Segment")["Sales"].describe()

print("\n========== SEGMENT-WISE SALES COMPARISON ==========")
print(segment_comparison.round(2))

# Save segment comparison
segment_comparison.to_csv(
    project_dir / "segment_sales_comparison.csv"
)

print("\nSegment comparison saved successfully.")


# ============================================================
# TASK 6: CONSOLIDATED STATISTICAL FINDINGS
# ============================================================

print("\n" + "=" * 60)
print("STATISTICAL ANALYSIS - KEY FINDINGS")
print("=" * 60)

for col in numeric_cols:

    mean_val = df[col].mean()
    median_val = df[col].median()
    std_val = df[col].std()
    skew_val = df[col].skew()

    print(f"\n{col}:")
    print(f"Mean: {mean_val:.2f}")
    print(f"Median: {median_val:.2f}")
    print(f"Standard Deviation: {std_val:.2f}")
    print(f"Skewness: {skew_val:.2f}")

    if mean_val > median_val:
        print("Observation: Mean is greater than median.")
    elif mean_val < median_val:
        print("Observation: Median is greater than mean.")
    else:
        print("Observation: Mean and median are equal.")

# Compare average sales across segments
print("\n========== CUSTOMER SEGMENT FINDINGS ==========")

print(
    "Consumer Average Sales:",
    round(consumer_sales.mean(), 2)
)

print(
    "Corporate Average Sales:",
    round(corporate_sales.mean(), 2)
)

if consumer_sales.mean() > corporate_sales.mean():
    print("Consumer segment has higher average sales.")
elif corporate_sales.mean() > consumer_sales.mean():
    print("Corporate segment has higher average sales.")
else:
    print("Both segments have equal average sales.")

# Final completion message
print("\n" + "=" * 60)
print("WEEK 4 DAY 1 STATISTICAL ANALYSIS COMPLETED")
print("=" * 60)

print("\nGenerated Deliverables:")
print("1. descriptive_statistics.csv")
print("2. sales_frequency_distribution.png")
print("3. percentile_analysis.csv")
print("4. quartile_analysis.csv")
print("5. sales_segment_boxplot.png")
print("6. segment_sales_comparison.csv")

# ============================================================
# END OF WEEK 4 - DAY 1
# ============================================================
