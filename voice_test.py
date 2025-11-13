import speech_recognition as sr

listener = sr.Recognizer()
with sr.Microphone() as source:
    print("🎙️ Say something...")
    voice = listener.listen(source)
    try:
        text = listener.recognize_google(voice)
        print("You said:", text)
    except:
        print("Sorry, I didn’t catch that.")
with sr.Microphone() as source:
    print("🎙️ Say something again...")
    voice = listener.listen(source)
    try:
        text = listener.recognize_google(voice)
        print("You said:", text)
    except:
        print("Sorry, I didn’t catch that.")        