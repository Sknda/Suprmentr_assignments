import pandas as pd
from sklearn.cluster import KMeans

data = {
    "Annual_Income": [15, 16, 17, 60, 62, 64, 90, 92, 94],
    "Spending_Score": [39, 81, 6, 50, 55, 52, 80, 83, 78]
}

df = pd.DataFrame(data)

X = df[["Annual_Income", "Spending_Score"]]

kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(X)

print("Customer Segments:")
print(df)