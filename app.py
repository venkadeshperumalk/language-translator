from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import speech_recognition as sr
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

app = Flask(__name__)
CORS(app)

r = sr.Recognizer()

@app.route("/listen", methods=["POST"])
def listen():
    data = request.json
    lang = data.get("language", "ta-IN")

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    text = r.recognize_google(audio, language=lang)
    translated = GoogleTranslator(source="auto", target="en").translate(text)

    # 🔊 create voice
    tts = gTTS(text=translated, lang="en")
    tts.save("output.mp3")

    return jsonify({
        "recognized": text,
        "translated": translated,
        "audio": "http://127.0.0.1:5000/audio"
    })

@app.route("/audio")
def audio():
    return send_file("output.mp3", mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(debug=True)
