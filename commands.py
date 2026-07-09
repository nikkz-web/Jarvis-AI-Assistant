from speech import speak
from browser import *
from apps import *
from system import *
from whatsapp import send_whatsapp
from camera import open_camera, take_photo
from search_files import find_file
from memory import remember, recall,show_memory, clear_memory
from music import play_pause, next_song, previous_song
from ai import ask_ai
from weather import get_weather

import wikipedia
import pyjokes
import datetime
import pyautogui
import os


def play_pause():
    pyautogui.press("playpause")
    return "Music toggled."


def next_song():
    pyautogui.press("nexttrack")
    return "Next song."


def previous_song():
    pyautogui.press("prevtrack")
    return "Previous song."


def execute(command):
    command = command.lower().strip()

    # ---------------- Google ----------------
    if "google" in command:
        speak("Opening Google")
        open_google()
        return "Opening Google"

    # ---------------- YouTube ----------------
    elif "youtube" in command:
        speak("Opening YouTube")
        open_youtube()
        return "Opening YouTube"

    # ---------------- Play Song ----------------
    elif command.startswith("play "):
        song = command.replace("play ", "")
        speak(f"Playing {song}")
        play_song(song)
        return f"Playing {song}"

        # ---------------- Notepad ----------------
    elif "notepad" in command:
        speak("Opening Notepad")
        open_notepad()
        return "Opening Notepad"

    # ---------------- Calculator ----------------
    elif "calculator" in command:
        speak("Opening Calculator")
        open_calculator()
        return "Opening Calculator"

    # ---------------- Battery ----------------
    elif "battery" in command:
        result = battery()
        speak(result)
        return result

    # ---------------- CPU ----------------
    elif "cpu" in command:
        result = cpu()
        speak(result)
        return result

    # ---------------- RAM ----------------
    elif "ram" in command:
        result = ram()
        speak(result)
        return result

    # ---------------- Time ----------------
    elif "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")
        return f"The time is {now}"

    # ---------------- Date ----------------
    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(today)
        return today

    # ---------------- Weather ----------------
    elif command.startswith("weather "):
        return "Weather service is not configured."

    # ---------------- Joke ----------------
    elif "joke" in command:
        joke = pyjokes.get_joke()
        speak(joke)
        return joke

    # ---------------- Wikipedia ----------------
    elif command.startswith("search "):
        item = command.replace("search ", "").strip()

        try:
            result = wikipedia.summary(item, sentences=2)
            speak(result)
            return result

        except wikipedia.exceptions.DisambiguationError:
            speak("Multiple results found. Let me ask AI.")
            answer = ask_ai(item)
            speak(answer)
            return answer

        except wikipedia.exceptions.PageError:
            speak("No Wikipedia page found. Let me ask AI.")
            answer = ask_ai(item)
            speak(answer)
            return answer

        except Exception:
            answer = ask_ai(item)
            speak(answer)
            return answer

    # ---------------- Screenshot ----------------
    elif "screenshot" in command:

        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

        filename = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"screenshots/{filename}.png"

        pyautogui.screenshot(path)

        speak("Screenshot saved successfully.")
        return f"Screenshot saved:\n{path}"

    # ---------------- Open Screenshot Folder ----------------
    elif "open screenshots" in command:

        os.startfile("screenshots")
        speak("Opening screenshots folder")
        return "Opening screenshots folder"

    # ---------------- Save Note ----------------
    elif command.startswith("note "):

        note = command.replace("note ", "").strip()

        with open("notes.txt", "a", encoding="utf-8") as file:
            file.write(note + "\n")

        speak("Note saved successfully.")
        return f"Saved Note:\n{note}"

    # ---------------- Read Notes ----------------
    elif "read notes" in command:

        try:
            with open("notes.txt", "r", encoding="utf-8") as file:
                notes = file.read()

            if notes.strip():
                speak(notes)
                return notes
            else:
                speak("No notes found.")
                return "No notes found."

        except FileNotFoundError:
            speak("No notes found.")
            return "No notes found."

    # ---------------- Volume ----------------
    elif command.startswith("volume "):

        try:
            level = int(command.replace("volume ", ""))

            result = set_volume(level)

            speak(result)
            return result

        except Exception as e:
            return f"Volume Error : {e}."

    # ---------------- WhatsApp ----------------
    elif command.startswith("send whatsapp "):

        text = command.replace("send whatsapp ", "").strip()

        try:
            name, message = text.split(" ", 1)
        except ValueError:
            return "Use: send whatsapp <name> <message>"

        result = send_whatsapp(name, message)
        speak(result)
        return result

    # ---------------- Camera ----------------
    elif "open camera" in command:
        speak("Opening camera")
        result = open_camera()
        return result

    # ---------------- Take Photo ----------------
    elif "take photo" in command:
        speak("Taking photo")
        result = take_photo()
        speak(result)
        return result


    # ---------------- Brightness ----------------
    elif command.startswith("brightness "):
        try:
            level = int(command.replace("brightness ", ""))
            result = set_brightness(level)
            speak(result)
            return result
        except:
            return "Use: brightness 50"

    # ---------------- Shutdown ----------------
    elif "shutdown" in command:
        result = shutdown_pc()
        speak(result)
        return result

    # ---------------- Restart ----------------
    elif "restart" in command:
        result = restart_pc()
        speak(result)
        return result

    # ---------------- Lock ----------------
    elif "lock computer" in command or "lock pc" in command:
        result = lock_pc()
        speak(result)
        return result

    # ---------------- File Search ----------------
    elif command.startswith("find "):

        filename = command.replace("find ", "").strip()

        result = find_file(filename)

        speak(result)

        return result


    # ---------------- Web Search ----------------
    elif command.startswith("search web "):

        query = command.replace("search web ", "").strip()

        result = search_web(query)

        speak(result)

        return result

     # ---------------- Open Folder ----------------
    elif command.startswith("open folder "):

        folder = command.replace("open folder ", "").strip()

        result = open_folder(folder)

        speak(result)

        return result

    # ---------------- Open Website ----------------
    elif command.startswith("open "):

        site = command.replace("open ", "").strip()

        result = open_website(site)

        speak(result)

        return result



    # ---------------- Remember ----------------
    elif command.startswith("remember "):

        text = command.replace("remember ", "")

        if " is " in text:
            key, value = text.split(" is ", 1)

            result = remember(key.strip(), value.strip())

            speak(result)

            return result

        return "Use: remember <thing> is <value>"


    # ---------------- Recall ----------------
    elif command.startswith("what is "):

        key = command.replace("what is ", "").strip()

        result = recall(key)

        speak(result)

        return result


    # ---------------- Show Memory ----------------
    elif "what do you remember" in command:

        result = show_memory()

        speak("Showing everything I remember.")

        return result


    # ---------------- Forget ----------------
    elif "forget everything" in command:

        result = clear_memory()

        speak(result)

        return result
    # ---------------- Exit ----------------
    elif "exit" in command or "quit" in command:
        speak("Goodbye Nikita. Have a nice day.")
        return "EXIT"

    # ---------------- AI ----------------
    else:

        try:
            answer = ask_ai(command)
            speak(answer)
            return answer

        except Exception as e:
            error = f"AI Error: {e}"
            speak("Sorry, I couldn't process your request.")
            return error