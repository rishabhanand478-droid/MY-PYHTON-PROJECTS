import sys
import time
import webbrowser
import traceback
import pyttsx3


import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio

import speech_recognition as sr



recognizer = sr.Recognizer()

recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8



music = {
    "sultan": "https://www.youtube.com/watch?v=abiL84EAWSY",
    "295": "https://www.youtube.com/watch?v=n_FCrCQ6-bA",
    "sky": "https://www.youtube.com/watch?v=DeumyOzKqgI",
    "montero": "https://www.youtube.com/watch?v=6swmTBVI83k"
}



def speak(text):

    print("\nJARVIS:", text)

    try:
        voice = pyttsx3.init("sapi5")

        voice.setProperty("rate", 170)
        voice.setProperty("volume", 1.0)

        voice.say(str(text))
        voice.runAndWait()
        voice.stop()

        del voice

    except Exception as error:

        print("VOICE ERROR:", error)



def listen():

    try:

        with sr.Microphone() as source:

            print("\nListening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.4
            )

            audio = recognizer.listen(
                source,
                timeout=4,
                phrase_time_limit=4
            )

        command = recognizer.recognize_google(audio)

        command = command.lower().strip()

        print("YOU:", command)

        return command

    except sr.WaitTimeoutError:

        print("Listening timeout.")
        return ""

    except sr.UnknownValueError:

        print("Could not understand.")
        return ""

    except sr.RequestError as error:

        print("Recognition error:", error)
        speak("Internet connection problem.")
        return ""

    except Exception as error:

        print("MICROPHONE ERROR:", error)
        return ""



def open_website(url, name):

    speak("Opening " + name)

    try:

        result = webbrowser.open_new_tab(url)

        if not result:
            speak("I could not open the browser.")

    except Exception as error:

        print("BROWSER ERROR:", error)
        speak("Browser error occurred.")




def play_music(song):

    song = song.lower().strip()

    if song in music:

        speak("Playing " + song)

        try:
            webbrowser.open_new_tab(music[song])

        except Exception as error:

            print("MUSIC ERROR:", error)
            speak("Unable to open music.")

    else:

        speak("Sorry, song not found.")

        print("Available songs:", list(music.keys()))


def process_command(command):

    command = command.lower().strip()

    print("PROCESSING COMMAND:", command)

    if "open google" in command:

        open_website(
            "https://www.google.com",
            "Google"
        )

    elif "open youtube" in command:

        open_website(
            "https://www.youtube.com",
            "YouTube"
        )

    elif "open facebook" in command:

        open_website(
            "https://www.facebook.com",
            "Facebook"
        )

    elif "open instagram" in command:

        open_website(
            "https://www.instagram.com",
            "Instagram"
        )

    elif command.startswith("play "):

        song = command[5:].strip()
        play_music(song)

    elif "time" in command:

        current_time = time.strftime("%I:%M %p")

        speak("The time is " + current_time)

    elif command in [
        "stop jarvis",
        "exit",
        "quit",
        "goodbye"
    ]:

        speak("Goodbye. Shutting down.")
        return False

    elif "hello" in command:

        speak("Hello. How can I help you?")

    else:

        speak("Sorry, I don't know that command.")

    return True


def main():

    

    speak("I am jarvis")

    speak("how may i help you")

    running = True

    while running:

        try:

            print("\n================================")
            print("WAITING FOR WAKE WORD: JARVIS")
            print("================================")

            word = listen()

            if "jarvis" not in word:
                continue

            speak("Yes, how can I help you?")

            command = listen()

            if not command:

                speak("I did not hear your command.")
                continue

            running = process_command(command)

        except KeyboardInterrupt:

            speak("Goodbye.")
            break

        except Exception as error:

            print("PROGRAM ERROR:", error)
            traceback.print_exc()

            time.sleep(1)

    print("JARVIS STOPPED")


if __name__ == "__main__":

    main()
    #by the way i am 12 year old