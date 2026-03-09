# Voice Interaction

import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):

    print("Mondi:", text)

    engine.say(text)
    engine.runAndWait()

def listen():

    with sr.Microphone() as source:

        print("Listening...")

        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)

        print("You:", command)

        return command.lower()

    except:
        return ""
