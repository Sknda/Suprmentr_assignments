import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Sample dataset
data = {
    "Message": [
        "Win a free iPhone now",
        "Limited time offer hurry up",
        "Meeting at 10 am tomorrow",
        "Call me when you are free",
        "Congratulations you won a lottery",
        "Important project discussion",
        "Get free coupons now",
        "Let's have lunch today"
    ],
    "Label": ["Spam", "Spam", "Not Spam", "Not Spam", "Spam", "Not Spam", "Spam", "Not Spam"]
}

df = pd.DataFrame(data)

# Convert labels to numbers
df["Label"] = df["Label"].map({"Spam": 1, "Not Spam": 0})

# Convert text into numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["Message"])
y = df["Label"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, predictions))

# Test with new message
new_message = ["Free gift waiting for you"]
new_message_vector = vectorizer.transform(new_message)
result = model.predict(new_message_vector)

if result[0] == 1:
    print("Spam Message")
else:
    print("Not Spam Message")