import pyttsx3
from decouple import config
from datetime import datetime
import speech_recognition as sr
from random import choice
from utils import opening_text

Username = config('USER', default='User')
Botname = config('BOTNAME', default='NIGEL')

engine = pyttsx3.init('sapi5')

#we set the rate at which we handle requests
engine.setProperty('rate', 190)

#set the volume of the voice
engine.setProperty('volume', 1.0)

#we set the voice of the assistant (male) is 0 femaile is 1
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

#starting our tts convo
def speak(text):
    """Used to speak the text passed to it"""
    engine.say(text)
    engine.runAndWait() #returns when the command queue is cleared

def greet_user():
    """Greets user according to the time of day"""
    hour = datetime.now().hour
    if (hour >= 6) and (hour < 12):
        speak(f"Good Morning {Username}")
    elif (hour >= 12) and (hour < 16):
        speak(f"Good afternoon {Username}")
    elif (hour >= 16) and (hour < 19):
        speak(f"Good Evening {Username}")
    speak(f"I am {Botname}. How may I assist you?")

def take_user_input():
    """Takes user input, recognizes it using speech recognition module and returns a string output"""
    try:
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print('Listening...')
            r.pause_threshold = 1
            audio = r.listen(source)
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-US')
    except Exception:
        print("Voice input is unavailable.")
        query = input("Type a command: ").strip()

    query = query.lower()
    if any(word in query for word in ("exit", "stop", "quit")):
        hour = datetime.now().hour
        if 21 <= hour or hour < 6:
            speak("Good night sir, take care!")
        else:
            speak("Have a good day sir!")
        raise SystemExit

    speak(choice(opening_text))
    return query