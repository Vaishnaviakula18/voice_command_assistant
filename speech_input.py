import speech_recognition as sr

recognizer = sr.Recognizer()

WAKE_WORDS = ["hey vaishnavi", "hi vaishnavi", "hello vaishnavi", "ok vaishnavi"]


def listen_wake_word():
    """Listen once for the wake word. Returns True if heard."""
    try:
        with sr.Microphone() as source:
            print("🌙 Waiting for wake word…")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)

        detected = recognizer.recognize_google(audio).lower()
        print("Heard:", detected)
        return any(w in detected for w in WAKE_WORDS)

    except sr.WaitTimeoutError:
        return False  # nothing said, just keep waiting
    except sr.UnknownValueError:
        return False  # speech not understood
    except sr.RequestError as e:
        print(f"⚠️ Speech service error (check internet): {e}")
        return False
    except OSError as e:
        print(f"⚠️ Microphone error: {e}")
        return False
    except Exception as e:  # does NOT catch Ctrl+C
        print(f"⚠️ Wake word error: {e}")
        return False


def listen_command():
    """Listen for one command. Returns text or None."""
    try:
        with sr.Microphone() as source:
            print("🎧 Listening for command…")
            recognizer.adjust_for_ambient_noise(source, duration=0.7)
            audio = recognizer.listen(source, timeout=6, phrase_time_limit=10)

        return recognizer.recognize_google(audio).strip()

    except sr.WaitTimeoutError:
        return None
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        print(f"⚠️ Speech service error (check internet): {e}")
        return None
    except OSError as e:
        print(f"⚠️ Microphone error: {e}")
        return None
    except Exception as e:  # does NOT catch Ctrl+C
        print(f"⚠️ Listen error: {e}")
        return None
