import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
import pyttsx3
import datetime

root = tk.Tk()
root.title("KAI 4.0 - Personal Assistant")
root.geometry("800x600")

# Load and animate GIF
label = tk.Label(root, bg="black")
label.pack(fill="both", expand=True)

gif = Image.open("robot.gif")
frames = [ImageTk.PhotoImage(f.copy()) for f in ImageSequence.Iterator(gif)]
frame_index = 0

def update_gif():
    global frame_index
    frame = frames[frame_index]
    label.config(image=frame)
    frame_index = (frame_index + 1) % len(frames)
    root.after(100, update_gif)

update_gif()

# Voice greeting
engine = pyttsx3.init()
hour = datetime.datetime.now().hour
if hour < 12:
    greeting = "Good morning Piyush Boss!"
elif hour < 18:
    greeting = "Good afternoon Piyush Boss!"
else:
    greeting = "Good evening Piyush Boss!"

engine.say(greeting)
engine.runAndWait()

root.mainloop()
import threading
from kai_voice import listen, process_command

def voice_loop():
    while True:
        command = listen()
        process_command(command)

# Start background listener thread
threading.Thread(target=voice_loop, daemon=True).start()
def process_command(command):
    if not command:
        return

    lang = detect(command)
    command = command.lower()

    # ---- Greetings ----
    if "hello" in command or "hi" in command:
        reply = "Hello Piyush Boss! How can I help you today?"

    # ---- Open YouTube ----
    elif "open youtube" in command:
        speak("Opening YouTube, Boss!")
        webbrowser.open("https://www.youtube.com")
        reply = "Done."

    # ---- Play a song on YouTube ----
    elif "play" in command and "on youtube" in command:
        song = command.replace("play", "").replace("on youtube", "").strip()
        speak(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)
        reply = "Playing now."

    # ---- Google Search ----
    elif "search" in command or "google" in command:
        topic = command.replace("search", "").replace("google", "").strip()
        speak(f"Searching for {topic}")
        pywhatkit.search(topic)
        reply = "Here’s what I found."

    # ---- Tell a joke ----
    elif "joke" in command:
        joke = pyjokes.get_joke()
        reply = joke

    # ---- Weather ----
    elif "weather" in command:
        city = "Lucknow"  # default
        words = command.split()
        for i, w in enumerate(words):
            if w.lower() == "in" and i + 1 < len(words):
                city = words[i + 1]
                break
        api_key = "949f200ef28524889a1f8aab7234099a"
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            data = requests.get(url).json()
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            reply = f"The temperature in {city} is {temp}°C with {desc}."
        except:
            reply = "Sorry, I couldn’t get the weather info right now."

    # ---- Time ----
    elif "time" in command:
        import datetime
        reply = f"It’s {datetime.datetime.now().strftime('%I:%M %p')}."

    # ---- Exit ----
    elif "bye" in command or "stop" in command:
        speak("Goodbye Boss! Shutting down KAI.")
        exit()

    else:
        reply = "Sorry, I didn’t understand that yet."

    # Translate reply back to same language if needed
    if lang != "en":
        reply = translator.translate(reply, dest=lang).text

    speak(reply, lang)

