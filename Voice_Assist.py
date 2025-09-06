import speech_recognition as sr
import pyttsx3
from datetime import datetime

def speak(text):
    engine= pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

def getaudio():
    r= sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now...")
        audio= r.listen(source)
        try:
            command= r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            return "Could not understand..."
        except sr.RequestError as e:
            return f"API error: {e}"
    return ""

def respond_to_command(command):
    if "hello" in command:
        speak("Hello! How can I assist you today?")
    elif "your name" in command:
        speak("I am your Python Voice Assistant.")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The current time is {now}")
    elif "date" in command:
        today = datetime.now().strftime("%B %d, %Y")
        speak(f"Today's date is {today}")
    elif "game" in command:
        speak("Let us play a game! Guess a number between 1 and 10. Do you want to start?")
        if "yes" in command:
            import random
            number = random.randint(1, 10)
            speak("I have chosen a number. Try to guess it!")
            if number in command:
                speak("Congratulations! You guessed it right.")
            else:
                speak("Better luck next time!")
        elif "no" in command:
            speak("Alright, maybe next time.")       
        speak("I have chosen a number. Try to guess it!")    
                    
    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False
    else:
        speak("I'm not sure how to respond to that...")
    return True    

def main():
    speak("Voice assistant activated. How can I help you?")
    while True:
        command = getaudio()
        if command and not respond_to_command(command):
            break

if __name__ == "__main__":
    main()        

