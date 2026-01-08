from transformers import pipeline

emotion_classifier = pipeline(
    "text-classification",
    model="bhadresh-savani/distilbert-base-uncased-emotion",
    top_k=None
)

def detect_emotion(text):
    predictions = emotion_classifier(text)[0]
    top_emotion = max(predictions, key=lambda x: x['score'])
    return top_emotion['label'], round(top_emotion['score'], 2)
