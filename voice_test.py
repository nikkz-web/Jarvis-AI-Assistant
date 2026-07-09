import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone(device_index=1) as source:
    print("Speak...")
    r.adjust_for_ambient_noise(source, duration=2)

    audio = r.listen(source)

print("Done recording.")

with open("test.wav", "wb") as f:
    f.write(audio.get_wav_data())

print("Saved as test.wav")