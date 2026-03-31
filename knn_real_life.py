# 1️.KNN in Netflix-like Recommendations

# Recommendation systems suggest movies or shows by finding users with similar viewing preferences.

# How KNN Works in This Case
# Each user has ratings for movies.
# The system calculates similarity between users.
# It finds the K most similar users (neighbors).
# Movies liked by those neighbors are recommended.

# Example:

# User	Action Movie	Comedy Movie	Drama Movie
# User A	    5	            2	            1
# User B	    4	            2	            1
# User C	    1	            5	            4

# User A is more similar to User B, so the system recommends movies liked by User B.

import numpy as np
from sklearn.neighbors import NearestNeighbors

# Movie ratings dataset
# [Action, Comedy, Drama]
users = np.array([
    [5, 2, 1],  # User A
    [4, 2, 1],  # User B
    [1, 5, 4]   # User C
])

# Create KNN model
model = NearestNeighbors(n_neighbors=2, metric='euclidean')
model.fit(users)

# Find similar users to User A
distances, indices = model.kneighbors([users[0]])

print("Nearest neighbors for User A:")
print(indices)