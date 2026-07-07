import pyttsx3
import threading

engine = pyttsx3.init()

voices = engine.getProperty("voices")

engine.setProperty("voice", voices[1].id)
engine.setProperty("rate", 175)

def _speak(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    threading.Thread(
        target=_speak,
        args=(text,),
        daemon=True
    ).start()