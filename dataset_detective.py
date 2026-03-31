import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()

df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target

df["species"] = df["species"].map(dict(enumerate(iris.target_names)))

# Display Top 5 Rows
print("Top 5 Rows:")
print(df.head())

# Find column with highest average value
numeric_cols = df.select_dtypes(include=['number'])
highest_column = numeric_cols.mean().idxmax()
print("\nColumn with Highest Average Value:", highest_column)

# Count missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())