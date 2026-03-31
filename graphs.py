import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target

# Bar Chart
species_counts = df["species"].value_counts()
plt.figure()
plt.bar(species_counts.index, species_counts.values)
plt.title("Bar Chart - Species Count")
plt.xlabel("Species")
plt.ylabel("Count")
plt.show()

# Pie Chart
plt.figure()
plt.pie(species_counts.values, labels=species_counts.index, autopct='%1.1f%%')
plt.title("Pie Chart - Species Distribution")
plt.show()

# Histogram
plt.figure()
plt.hist(df["sepal length (cm)"], bins=10)
plt.title("Histogram - Sepal Length Distribution")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()