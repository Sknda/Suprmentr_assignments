import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    "Annual_Income": [15, 16, 17, 60, 62, 64, 90, 92, 94],
    "Spending_Score": [39, 81, 6, 50, 55, 52, 80, 83, 78]
}

df = pd.DataFrame(data)

kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(df)

print(df)
plt.figure()
plt.scatter(df["Annual_Income"], df["Spending_Score"], c=df["Cluster"])
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segments")
plt.show()