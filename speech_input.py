import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Pick Samantha voice
voices = engine.getProperty('voices')
for v in voices:
    if "samantha" in v.name.lower():
        engine.setProperty('voice', v.id)

engine.setProperty('rate', 175)


def speak(text):
    print(f"💬 Assistant: {text}")
    engine.say(text)
    engine.runAndWait()


# 🔥 Wake word listener (only once)
def listen_wake_word():
    """Listen for 'Hey Vaishnavi' ONCE"""
    try:
        with sr.Microphone() as source:
            print("🌙 Waiting for wake word…")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)

        detected = recognizer.recognize_google(audio).lower()
        print("Heard:", detected)

        if "hey vaishnavi" in detected or "hi vaishnavi" in detected:
            return True
        else:
            return False

    except:
        return False


# 🔥 Regular command listener
def listen_command():
    try:
        with sr.Microphone() as source:
            print("🎧 Listening for command…")
            recognizer.adjust_for_ambient_noise(source, duration=0.7)
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=10)

        command = recognizer.recognize_google(audio)
        return command.strip()

    except:
        return None
