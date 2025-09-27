from transformers import pipeline
import google.generativeai as genai

# Define Gemini model (from config.py setup)
gemini_model = genai.GenerativeModel('gemini-1.5-flash')

# HuggingFace pipelines
emotion_model = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")
hate_speech_model = pipeline("text-classification", model="patrickquick/BERTicelli")
clickbait_model = pipeline("text-classification", model="elozano/bert-base-cased-clickbait-news")

# Optional sentiment model
sentiment_model = pipeline("text-classification", model="nlptown/bert-base-multilingual-uncased-sentiment")
