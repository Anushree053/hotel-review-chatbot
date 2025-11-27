import streamlit as st
from review_utils import detect_language, translate_to_english, get_sentiment, generate_response

st.set_page_config(page_title="Hotel Review Chatbot", layout="centered")
st.title(" Hotel Review Chatbot")
st.write("Enter a hotel review in any language:")

review = st.text_area(" Your Review:")
if st.button("Analyze"):
    if not review.strip():
        st.warning("Please enter a review.")
    else:
        lang = detect_language(review)
        st.write(f" Detected Language: `{lang}`")
        
        english_review = translate_to_english(review)
        st.write("Translated Review:", english_review)
        
        sentiment = get_sentiment(english_review)
        st.write(" Sentiment:", sentiment)
        
        response = generate_response(sentiment)
        st.success(" Chatbot Reply:")
        st.info(response)