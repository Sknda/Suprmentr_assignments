import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# Create dataset
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 85]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

X = df[["Study_Hours"]]   # Feature
y = df["Marks"]           # Label

model = LinearRegression()
model.fit(X, y)

# Predict marks for 9 study hours
predicted_marks = model.predict([[9]])

print("\nPredicted Marks for 9 Study Hours:", round(predicted_marks[0], 2))