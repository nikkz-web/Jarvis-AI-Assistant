import speech_recognition as sr

print(sr.Microphone.list_microphone_names())

r = sr.Recognizer()

mic = sr.Microphone()

with mic as source:
    print("Microphone opened...")
    r.adjust_for_ambient_noise(source, duration=2)
    print("Speak now...")

    audio = r.listen(
        source,
        timeout=15,
        phrase_time_limit=10
    )

print("Recognizing...")

try:
    text = r.recognize_google(audio)
    print("You said:", text)
except Exception as e:
    print(e)