import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import string

data = pd.read_csv("college_faq.csv")

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

data["question"] = data["question"].apply(clean_text)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["question"])

def chatbot_response(user_input):
    user_input = clean_text(user_input)
    user_vector = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vector, X)
    score = similarity.max()
    index = similarity.argmax()

    if score < 0.3:
        return "Sorry, I don't understand your question."

    return data["answer"][index]