
import pandas as pd
import numpy as np
import os

# Load dataset
file_path = "dataset/Business_Sales_Data.xlsx"

df = pd.read_excel(file_path)

# Display first five rows
print("FIRST FIVE ROWS:")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())


# STEP 2: DATA CLEANING

print("\n========== DATA CLEANING ==========")

# 1. Remove extra spaces from column names
df.columns = df.columns.str.strip()

print("\nUpdated Column Names:")
print(df.columns.tolist())

# 2. Handle missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Replace missing Discount Band with 'No Discount'
df["Discount Band"] = df["Discount Band"].fillna("No Discount")

# 3. Convert Date column into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# 4. Check data types
print("\nUpdated Data Types:")
print(df.dtypes)

# 5. Verify missing values
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 6. Verify duplicate records
print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())

# 7. Display cleaned dataset
print("\nCleaned Dataset:")
print(df.head())

# 8. Save cleaned dataset
os.makedirs("output", exist_ok=True)

df.to_csv("output/cleaned_business_data.csv", index=False)

print("\nCleaned dataset saved successfully!")

# STEP 3: EXPLORATORY DATA ANALYSIS (EDA)

print("\n========== EXPLORATORY DATA ANALYSIS ==========")

# 1. Dataset information
print("\nDataset Shape:")
print(df.shape)

# 2. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 3. Unique values in categorical columns
print("\nUnique Values:")
for col in df.select_dtypes(include="object").columns:
    print(f"{col}: {df[col].nunique()}")

# 4. Total business metrics
print("\n========== BUSINESS OVERVIEW ==========")

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Discounts:", df["Discounts"].sum())
print("Average Sales:", df["Sales"].mean())
print("Average Profit:", df["Profit"].mean())