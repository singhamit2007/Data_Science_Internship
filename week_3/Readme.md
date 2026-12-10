# Week 3: Python & Data Wrangling

## Project Overview
This project focuses on cleaning, manipulating, and analyzing a dataset using Python and its data science libraries. The main objective is to handle missing values, remove duplicate records, filter data, create new columns, and visualize the results.

## Dataset
The project uses an exercise dataset (`data.csv`) containing information about exercise duration, date, pulse, maximum pulse, and calories burned.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Tasks Performed

1. Loaded and inspected the CSV dataset using Pandas.
2. Identified and handled missing values.
3. Removed duplicate records.
4. Corrected date formats.
5. Filtered rows based on specific conditions.
6. Created new columns:
   - Calories_per_Minute
   - Exercise_Category
7. Created data visualizations using Matplotlib and Seaborn.
8. Exported the cleaned dataset into a new CSV file.

## Data Visualizations

Three visualizations were created:

- Bar Chart: Average Calories Burned by Exercise Category.
- Scatter Plot: Exercise Duration vs Calories Burned.
- Histogram: Distribution of Calories Burned.

## Project Structure

```text
Week-03-Python-Data-Wrangling/
│
├── dataset/
│   └── data.csv
│
├── python_code/
│   └── data_cleaning.py
│
├── output/
│   ├── cleaned_data.csv
│   ├── 01_calories_bar_chart.png
│   ├── 02_duration_scatter_plot.png
│   └── 03_calories_histogram.png
│
│
└── README.md
```

## How to Run the Project

1. Install Python.
2. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

3. Run the Python script:

```bash
python python_code/data_cleaning.py
```

## Conclusion

This project provided practical experience in Python programming, data cleaning, data manipulation, and visualization. It helped demonstrate how Pandas can be used to transform a messy dataset into a structured and useful dataset for analysis.
