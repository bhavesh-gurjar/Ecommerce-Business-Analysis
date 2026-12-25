import pandas as pd
import numpy as np
from scipy import stats

# Load cleaned dataset
df = pd.read_excel("data/raw/cleaned/Superstore_Cleaned.xlsx")

# Display first 5 rows
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Total records
print("\nTotal Records:", len(df))

# Statistical Analysis

print("\n========== STATISTICAL ANALYSIS ==========")

# Mean
print("\nMean:")
print("Sales Mean:", df["Sales"].mean())
print("Profit Mean:", df["Profit"].mean())
print("Quantity Mean:", df["Quantity"].mean())

# Median
print("\nMedian:")
print("Sales Median:", df["Sales"].median())
print("Profit Median:", df["Profit"].median())
print("Quantity Median:", df["Quantity"].median())

# Mode
print("\nMode:")
print("Sales Mode:", df["Sales"].mode()[0])
print("Profit Mode:", df["Profit"].mode()[0])
print("Quantity Mode:", df["Quantity"].mode()[0])

# Standard Deviation Analysis

print("\n========== STANDARD DEVIATION ==========")

print("Sales Std Dev:", df["Sales"].std())
print("Profit Std Dev:", df["Profit"].std())
print("Quantity Std Dev:", df["Quantity"].std())

# Correlation Analysis

print("\n========== CORRELATION ANALYSIS ==========")

correlation = df[["Sales", "Profit", "Quantity", "Discount"]].corr()

print(correlation.to_string())

# Descriptive Statistics Summary

print("\n========== DESCRIPTIVE STATISTICS ==========")

print(df[["Sales", "Profit", "Quantity", "Discount"]].describe())

# Category-wise Statistical Analysis

print("\n========== CATEGORY-WISE ANALYSIS ==========")

category_analysis = df.groupby("Category")[["Sales", "Profit", "Quantity"]].agg(
    ["sum", "mean"]
)

print(category_analysis.to_string())

# Region-wise Statistical Analysis

print("\n========== REGION-WISE ANALYSIS ==========")

region_analysis = df.groupby("Region")[["Sales", "Profit", "Quantity"]].agg(
    ["sum", "mean"]
)

print(region_analysis.to_string())


# Export Statistical Analysis

summary = df[["Sales", "Profit", "Quantity", "Discount"]].describe()

summary.to_csv("reports/statistical_summary.csv")

print("\nStatistical summary exported successfully!")

