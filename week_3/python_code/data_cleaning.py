
# Week 3: Python and Data Wrangling

# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("Python Data Wrangling Project Started!")

# Load the dataset
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "dataset" / "data.csv"

df = pd.read_csv(file_path)


# Step 8: Handling Missing Values

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing numerical values with column median
df['Calories'] = df['Calories'].fillna(df['Calories'].median())

# Fill missing date values using forward fill
df['Date'] = df['Date'].ffill()

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# Step 9: Removing Duplicate Records

print("\nDuplicates Before Removal:")
print(df.duplicated().sum())

# Remove duplicate records
df.drop_duplicates(inplace=True)

print("\nDuplicates After Removal:")
print(df.duplicated().sum())


# Step 10: Correcting Date Format

df['Date'] = pd.to_datetime(
    df['Date'].astype(str).str.strip("'\""),
    format='mixed',
    errors='coerce'
)

print("\nCorrected Date Column:")
print(df['Date'].head(10))


# Step 11: Filtering Rows

# Filter records where Duration is greater than 45
filtered_data = df[df['Duration'] > 45]

print("\nRecords with Duration Greater Than 45:")
print(filtered_data)

# Filter records where Calories are greater than 300
high_calories = df[df['Calories'] > 300]

print("\nRecords with Calories Greater Than 300:")
print(high_calories)


# Step 12: Creating New Columns

# Calculate calories burned per minute
df['Calories_per_Minute'] = (
    df['Calories'] / df['Duration']
).round(2)

# Categorize exercise duration
df['Exercise_Category'] = np.where(
    df['Duration'] <= 30, 'Short',
    np.where(df['Duration'] <= 60, 'Moderate', 'Long')
)

print("\nDataset After Creating New Columns:")
print(df.head(10))


# Set output folder path
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
output_folder = project_folder / "output"

# Create output folder if it does not exist
output_folder.mkdir(exist_ok=True)


# Step 13: Data Visualization using Matplotlib

# Calculate average calories by exercise category
category_calories = df.groupby('Exercise_Category')['Calories'].mean()

# Create bar chart
plt.figure(figsize=(8, 5))

category_calories.plot(kind='bar')

plt.title('Average Calories Burned by Exercise Category')
plt.xlabel('Exercise Category')
plt.ylabel('Average Calories Burned')
plt.xticks(rotation=0)

plt.tight_layout()

# Save chart
plt.savefig(output_folder / "01_calories_bar_chart.png")

plt.show()


# Step 14: Scatter Plot using Seaborn

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Duration',
    y='Calories',
    hue='Exercise_Category'
)

plt.title('Exercise Duration vs Calories Burned')
plt.xlabel('Duration (Minutes)')
plt.ylabel('Calories Burned')

plt.tight_layout()

plt.savefig(output_folder / "02_duration_scatter_plot.png")

plt.show()


# Step 15: Histogram using Matplotlib

plt.figure(figsize=(8, 5))

plt.hist(df['Calories'], bins=10, edgecolor='black')

plt.title('Distribution of Calories Burned')
plt.xlabel('Calories')
plt.ylabel('Frequency')

plt.tight_layout()

plt.savefig(output_folder / "03_calories_histogram.png")

plt.show()


# Step 16: Export Cleaned Dataset

df.to_csv(output_folder / "cleaned_data.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Final Dataset Shape:", df.shape)
