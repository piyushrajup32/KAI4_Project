# kai_voice.py
import speech_recognition as sr
import pyttsx3
from langdetect import detect
from googletrans import Translator

# Initialize text-to-speech
engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)  # female voice
engine.setProperty("rate", 180)

translator = Translator()

def speak(text, lang="en"):
    """Speak text using pyttsx3"""
    print("🗣️  KAI:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen from microphone and return recognized text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print("👂 You said:", text)
            return text
        except sr.UnknownValueError:
            speak("Sorry, I didn’t catch that.")
            return ""
        except sr.RequestError:
            speak("Speech service is unavailable right now.")
            return ""

def process_command(command):
    """Understand language, translate if needed, and respond"""
    if not command:
        return

    lang = detect(command)
    print(f"Detected language: {lang}")

    # basic demo responses
    if "hello" in command.lower() or "hi" in command.lower():
        reply = "Hello Piyush Boss! How are you today?"
    elif "kaisa" in command.lower():
        reply = "Main bilkul theek hoon, Piyush Boss!"
    elif "time" in command.lower():
        import datetime
        reply = f"The time is {datetime.datetime.now().strftime('%I:%M %p')}"
    else:
        reply = "Sorry, I didn’t understand that yet."

    # translate reply back to same language if needed
    if lang != "en":
        reply = translator.translate(reply, dest=lang).text

    speak(reply, lang)
import pywhatkit
import pyjokes
import requests
import webbrowser
import json

with open("memory.json", "r") as f:
    memory = json.load(f)
preferences = memory["preferences"]
custom_commands = memory["custom_commands"]
