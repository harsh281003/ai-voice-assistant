import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import openai
from gtts import gTTS
import pygame
import os

# Optional: Try importing musicLibrary
try:
    import musicLibrary  # Ensure it has: musicLibrary.music = {'songname': 'link'}
except ImportError:
    musicLibrary = None

# API keys
newsapi = " "
openai.api_key = " "

# Voice output (Google Text-to-Speech)
def speak(text):
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save('temp.mp3')
    pygame.mixer.init()
    pygame.mixer.music.load('temp.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.unload()
    os.remove('temp.mp3')

# OpenAI GPT Processing
def aiProcess(command):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a virtual assistant named Jarvis skilled in general tasks like Alexa. Give short responses."},
                {"role": "user", "content": command}
            ]
        )
        return response['choices'][0]['message']['content']
    except Exception as e:
        print("OpenAI Error:", e)
        return "Sorry, I couldn't process your request."

# Fetch News
def fetch_news():
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
        r = requests.get(url)
        data = r.json()
        articles = data.get("articles", [])
        if not articles:
            speak("No news articles found.")
        else:
            speak("Here are the top headlines:")
            for article in articles[:5]:
                speak(article['title'])
    except Exception as e:
        print("News fetch error:", e)
        speak("Sorry, I could not fetch the news.")

# Handle Commands
def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
    elif c.startswith("play"):
        if musicLibrary:
            try:
                song = c.split(" ")[1]
                print(f"You are listening: {song}")
                link = musicLibrary.music.get(song)
                if link:
                    webbrowser.open(link)
                else:
                    speak("Sorry, I couldn't find that song.")
            except IndexError:
                speak("Please say the song name after 'play'.")
        else:
            speak("Music library not available.")
    elif "news" in c or "headline" in c:
        fetch_news()
    else:
        print(f"Command is: {c}")
        output = aiProcess(c)
        print("OpenAI says:", output)
        speak(output)

# Main Loop
if __name__ == "__main__":
    speak("Initializing Eren....")
    recognizer = sr.Recognizer()
    try:
        while True:
            print("Recognizing wake word...")
            try:
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source)
                    print("Listening...")
                    audio = recognizer.listen(source, timeout=2, phrase_time_limit=3)
                word = recognizer.recognize_google(audio)
                if word.lower() == "Eren"|| "Airen":
                    speak("Yes?")
                    with sr.Microphone() as source:
                        print("Eren Active...")
                        audio = recognizer.listen(source)
                        command = recognizer.recognize_google(audio)
                        print("Command:", command)
                        processCommand(command)

            except sr.UnknownValueError:
                print("Could not understand audio.")
            except sr.WaitTimeoutError:
                print("Listening timed out.")
            except Exception as e:
                import traceback
                traceback.print_exc()
                speak("Something went wrong.")

    except KeyboardInterrupt:
        print("\nShutting down Jarvis...")
        speak("Shutting down. Goodbye!")
