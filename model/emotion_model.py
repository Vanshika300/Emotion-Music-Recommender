from transformers import pipeline

emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)

def detect_emotion(text):
    predictions = emotion_classifier(text)[0]
    top_emotion = max(predictions, key=lambda x: x['score'])
    return top_emotion['label'], round(top_emotion['score'], 2)