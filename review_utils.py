from langdetect import detect
from googletrans import Translator
from textblob import TextBlob

translator = Translator()

def detect_language(text):
    return detect(text)

def translate_to_english(text):
    return translator.translate(text, dest='en').text

def get_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

def generate_response(sentiment):
    if sentiment == "Positive":
        return "Thank you for your kind words! 😊"
    elif sentiment == "Negative":
        return "We're really sorry for your experience. We'll work on it. 🙏"
    else:
        return "Thanks for your feedback. We'll take it into account. 👍"