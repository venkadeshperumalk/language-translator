# Voice Translator Web Application
A real-time voice translator web application built using Python Flask and HTML/CSS/JavaScript.
This project captures speech from the microphone, converts it into text, translates it into English, and plays the translated voice output.

## Features

Speech Recognition using microphone
Multi-language support
Tamil
Hindi
Malayalam
Telugu
 Automatic translation to English
🔊 Text-to-Speech audio playback
 Flask backend API
 Simple and responsive frontend UI
 Frontend and backend connected using Fetch API

## Technologies Used

### Backend
Python\
Flask\
Flask-CORS\
SpeechRecognition\
Google Translator (deep_translator)\
gTTS (Google Text-to-Speech)

### Frontend
HTML\
CSS\
JavaScript
## Installation

### Clone the Repository
git clone https://github.com/venkadeshperumalk/language-translator.git
cd voice-translator

### Install Required Packages
pip install flask flask-cors\
SpeechRecognition\
deep-translator gtts pyaudio

### PyAudio Installation Issue
If pyaudio fails to install:
#### Windows
pip install pipwin
pipwin install pyaudio

### Linux
sudo apt-get install portaudio19-dev
pip install pyaudio

## Run the Application
### Start Flask Server

python app.py

Server runs at:
http://127.0.0.1:5000

### Open Frontend
Open index.html in your browser.

OR

Use VS Code Live Server Extension.

## Working process

 #### Step 1

User selects a language from the dropdown.

#### Step 2

Click Start Speaking.

#### Step 3

Backend captures microphone audio using SpeechRecognition.

#### Step 4

Speech is converted into text.

#### Step 5

Text is translated into English using Google Translator.

#### Step 6

gTTS converts translated text into voice.

#### Step 7

Frontend displays:

Recognized Text
Translated Text

and automatically plays translated audio.
## Screenshots

<img width="1899" height="919" alt="Screenshot 2026-05-20 233235" src="https://github.com/user-attachments/assets/4c172a68-b6b9-4009-b3dd-e94567fa7073" />

## API End Points
POST /listen

Recognizes and translates speech.\

Request Body
{
  "language": "ta-IN"
}

Response

{
  "recognized": "வணக்கம்",\
  "translated": "Hello",\
  "audio": "http://127.0.0.1:5000/audio"
}\

GET /audio

Returns generated translated audio file.