from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training data
reviews = [
    "This movie is amazing",
    "I love this film",
    "Very bad movie",
    "I hate this movie",
    "Awesome story"
]

labels = ["Positive", "Positive", "Negative", "Negative", "Positive"]

# Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(reviews)

# Train model
model = MultinomialNB()
model.fit(X, labels)

# Test reviews
test_reviews = [
    "I love this movie",
    "This movie is bad",
    "Amazing film",
    "Waste of time",
    "Very good movie"
]

test_X = vectorizer.transform(test_reviews)
predictions = model.predict(test_X)

for review, sentiment in zip(test_reviews, predictions):
    print(review, "->", sentiment)