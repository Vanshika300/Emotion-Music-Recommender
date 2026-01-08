from flask import Flask, render_template, request
from model.emotion_model import detect_emotion
import json

app = Flask(__name__)

# Load music data with UTF-8
with open("data/music_data.json", encoding="utf-8") as f:
    music_data = json.load(f)

# Emotion → Emoji mapping
emotion_emoji = {
    "joy": "😄",
    "sadness": "😢",
    "anger": "😡",
    "fear": "😨",
    "love": "❤️"
}

@app.route("/", methods=["GET", "POST"])
def index():
    emotion = None
    confidence = None
    songs = []
    emoji = "🎧"

    if request.method == "POST":
        text = request.form["text"]
        emotion, confidence = detect_emotion(text)
        songs = music_data.get(emotion, [])
        emoji = emotion_emoji.get(emotion, "🎧")

    return render_template(
        "index.html",
        emotion=emotion,
        confidence=confidence,
        songs=songs,
        emoji=emoji
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)