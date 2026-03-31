import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "Area": [1000, 1500, 2000, 2500, 3000],
    "Price": [200000, 300000, 400000, 500000, 600000]
}

df = pd.DataFrame(data)

# Feature and label
X = df[["Area"]]
y = df["Price"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict prices for existing data
predicted_prices = model.predict(X)

print("Predicted Prices for Training Data:")
for area, price in zip(df["Area"], predicted_prices):
    print(f"Area: {area} sq ft -> Predicted Price: {price:.2f}")

# Test with new input
new_area = [[2200]]
new_price = model.predict(new_area)

print(f"\nPredicted price for 2200 sq ft house: {new_price[0]:.2f}")