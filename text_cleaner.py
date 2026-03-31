import string
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [word for word in words if word not in ENGLISH_STOP_WORDS]
    
    return " ".join(words)

sentence = "Hello!!! I am learning Machine Learning, and it is very interesting."
cleaned = clean_text(sentence)

print("Original:", sentence)
print("Cleaned:", cleaned)