import pyttsx3


class VoiceAssistant:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.setup_voice()

    def setup_voice(self):
        """Use the Samantha voice if available, otherwise the first voice."""
        try:
            voices = self.engine.getProperty("voices")
            selected = None

            for voice in voices:
                if "samantha" in voice.name.lower():
                    selected = voice
                    print("✅ Voice set to Samantha")
                    break

            if selected is None and voices:
                selected = voices[0]
                print("✅ Using default voice (Samantha not found)")

            if selected is not None:
                self.engine.setProperty("voice", selected.id)

        except Exception as e:
            print(f"⚠️ Voice setup error: {e}")

        # Always set these (previously skipped when Samantha was found)
        self.engine.setProperty("rate", 175)
        self.engine.setProperty("volume", 0.9)

    def speak(self, text):
        """Speak text and WAIT until finished, so the microphone
        does not pick up the assistant's own voice."""
        print(f"💬 Assistant: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"🚫 Speech error: {e}")


# Single global instance
assistant = VoiceAssistant()


def speak(text):
    """Main speak function"""
    assistant.speak(text)
