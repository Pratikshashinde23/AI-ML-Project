# --------------------- STREAMLIT APP ---------------------
import streamlit as st
import joblib
import re
from database import create_db, insert_review, fetch_reviews

# ---------------------
# Load Model & Vectorizer
# ---------------------
model = joblib.load("model/sentiment_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")

# ---------------------
# Text Cleaning
# ---------------------
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'<.*?>', ' ', text)
    text = re.sub(r'http\S+', ' ', text)
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# ---------------------
# Positive Words Boost
# ---------------------
POSITIVE_WORDS = [
    "good", "great", "excellent", "amazing", "love", "perfect", 
    "best", "awesome", "fantastic", "highly recommend", "fast", "wonderful"
]

# ---------------------
# Predict Sentiment
# ---------------------
def predict_sentiment(review):
    clean_review = clean_text(review)
    
    # Check if any positive word exists in review
    for word in POSITIVE_WORDS:
        if word in clean_review:
            return "Positive"
    
    X = vectorizer.transform([clean_review])
    proba = model.predict_proba(X)[0]  # [negative_prob, positive_prob]
    
    # Threshold can be adjusted if necessary
    label = "Positive" if proba[1] >= 0.3 else "Negative"
    
    st.write(f"Negative probability: {proba[0]:.2f}")
    st.write(f"Positive probability: {proba[1]:.2f}")
    
    return label

# ---------------------
# Streamlit App
# ---------------------
st.title("Amazon Review Sentiment Analysis")
st.write("Enter your review below:")

# Create DB if not exists
create_db()

# Input from user
review_input = st.text_area("Review Text", key="review_input")

if st.button("Predict Sentiment", key="predict_btn"):
    if review_input.strip() != "":
        sentiment = predict_sentiment(review_input)
        st.success(f"Predicted Sentiment: {sentiment}")
        insert_review(review_input, sentiment)
    else:
        st.warning("Please enter a review.")

st.markdown("---")
st.subheader("Last Reviews from Database")
n = st.number_input("Number of reviews to fetch:", min_value=1, max_value=20, value=5, step=1, key="fetch_number")

if st.button("Fetch Reviews", key="fetch_btn"):
    rows = fetch_reviews(n)
    for r in rows:
        st.write(f"{r[2]}** : {r[1]}")