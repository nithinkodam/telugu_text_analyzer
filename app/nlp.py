from .models import gemini_model, emotion_model, hate_speech_model, clickbait_model, sentiment_model

def translate_telugu_to_english(telugu_text: str) -> str:
    """Translate Telugu to English using Gemini."""
    try:
        prompt = f"""
        Translate the following Telugu text to English.
        Telugu: {telugu_text}
        English:
        """
        response = gemini_model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Translation error: {e}")
        return telugu_text

def analyze_text_in_telugu(telugu_text: str) -> dict:
    """Analyze Telugu text: sentiment, emotion, hate speech, clickbait."""
    english_text = translate_telugu_to_english(telugu_text)

    # Sentiment
    try:
        sentiment_result = sentiment_model(english_text)[0]['label']
        sentiment = {"1 star":"Negative","2 stars":"Negative","3 stars":"Neutral","4 stars":"Positive","5 stars":"Positive"}.get(sentiment_result, "Unknown")
    except:
        sentiment = "Unknown"

    # Emotion
    try:
        emotion_result = emotion_model(english_text)[0]['label'].title()
        emotion = {
            'Anger': 'Anger',
            'Disgust': 'Anger',
            'Fear': 'Fear',
            'Joy': 'Happy',
            'Surprise': 'Happy',
            'Neutral': 'Neutral',
            'Sadness': 'Sad'
        }.get(emotion_result, 'Unknown')
    except:
        emotion = "Unknown"

    # Hate speech
    try:
        hate_speech_result = hate_speech_model(english_text)[0]['label']
        hate_speech = {'NOT': 'No', 'OFF': 'Yes'}.get(hate_speech_result, "Unknown")
    except:
        hate_speech = "Unknown"

    # Clickbait
    try:
        clickbait_result = clickbait_model(english_text)[0]['label']
        clickbait = {'NEGATIVE': 'No', 'POSITIVE': 'Yes'}.get(clickbait_result, "Unknown")
    except:
        clickbait = "Unknown"

    return {
        "original_text": telugu_text,
        "translated_text": english_text,
        "sentiment": sentiment,
        "emotion": emotion,
        "hate_speech": hate_speech,
        "clickbait": clickbait
    }
