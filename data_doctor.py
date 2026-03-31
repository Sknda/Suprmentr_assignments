import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target
df["species"] = df["species"].map(dict(enumerate(iris.target_names)))

# Introduce missing values
df.loc[0, "sepal length (cm)"] = None
df.loc[5, "petal width (cm)"] = None

# Add duplicate rows
df = pd.concat([df, df.iloc[0:2]], ignore_index=True)

# Introduce inconsistent text formatting
df["species"] = df["species"].str.upper()

print("Before Cleaning:")
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())



# Handle missing values (fill with column mean)
df.fillna(df.mean(numeric_only=True), inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# 3️⃣ Standardize text (convert to lowercase)
df["species"] = df["species"].str.lower()

print("\nAfter Cleaning:")
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())

print("\nCleaned Dataset Preview:")
print(df.head())