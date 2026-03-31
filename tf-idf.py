from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "Machine learning is very useful",
    "Python is used for machine learning",
    "Data science uses python",
    "Machine learning and data science are related",
    "Python is popular in data science"
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(documents)

feature_names = vectorizer.get_feature_names_out()

# Print top words for each document
for i, doc in enumerate(X):
    print(f"\nDocument {i+1} Top Words:")
    scores = zip(feature_names, doc.toarray()[0])
    sorted_words = sorted(scores, key=lambda x: x[1], reverse=True)
    for word, score in sorted_words[:3]:
        print(word, round(score, 2))