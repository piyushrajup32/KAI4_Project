import json
import pyttsx3
import speech_recognition as sr
from datetime import datetime
from memory_manager import load_memory, save_memory, get, set_key, set_nested, show_memory

# Load memory
with open("memory.json", "r") as f:
    memory = json.load(f)

owner = memory["owner_name"]
assistant = memory["assistant_name"]
default_language = memory.get("language", "auto")

# Initialize TTS engine
engine = pyttsx3.init()
voices = engine.getProperty("voices")

# Set female voice
for v in voices:
    if "female" in v.name.lower() or "zira" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

# Speak function
def speak(text, lang="en"):
    # pyttsx3 cannot directly switch to Hindi pronunciation, but it can still speak English text.
    print(f"{assistant}: {text}")
    engine.say(text)
    engine.runAndWait()

# Greeting
def greet_user():
    hour = datetime.now().hour
    if 0 <= hour < 12:
        greet = "Good morning"
    elif 12 <= hour < 18:
        greet = "Good afternoon"
    else:
        greet = "Good evening"
    speak(f"{greet}, {owner}! I'm {assistant}, your personal assistant. How can I help you today?")

# Listen function
def listen():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        audio = listener.listen(source)
        try:
            # detect language automatically
            command = listener.recognize_google(audio, language="en-IN")  # en-IN can detect Hindi+English better
            print(f"You said: {command}")
            return command
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that. Please say again.")
            return ""
        except sr.RequestError:
            speak("Sorry, the service is down.")
            return ""

# Main loop
def main():
    greet_user()
    while True:
        command = listen()
        command_lower = command.lower()

        if "stop" in command_lower or "bye" in command_lower:
            speak(f"Goodbye {owner}, have a great day!")
            break
        elif "your name" in command_lower or "tumhara naam" in command_lower:
            speak(f"My name is {assistant}, your personal assistant.")
        elif "how are you" in command_lower or "kaise ho" in command_lower:
            speak("I'm doing great, thank you for asking!")
        elif "time" in command_lower or "samay" in command_lower:
            now = datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {now}.")
        else:
            speak("I'm still learning, please teach me more!")
if __name__ == "__main__":
    main()
   
