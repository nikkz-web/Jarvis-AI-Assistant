from wake_word import wait_for_wake_word
from speech import speak
from commands import execute
from listen import listen

speak("Hello Nikita. Jarvis is online.")

while True:

    # Wake word ka wait
    wait_for_wake_word()

    speak("Yes Nikita, I am listening.")

    # Command suno
    command = listen()

    if command == "exit":
        speak("Goodbye Nikita")
        break

    if command != "":
        execute(command)