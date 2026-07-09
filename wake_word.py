import speech_recognition as sr

def wait_for_wake_word():
    r = sr.Recognizer()

    while True:
        with sr.Microphone() as source:
            print("Waiting for wake word...")
            r.adjust_for_ambient_noise(source, duration=0.5)

            try:
                audio = r.listen(source, timeout=5)
                text = r.recognize_google(audio).lower()

                print(text)

                if "hey jarvis" in text or "jarvis" in text:
                    return True

            except:
                pass