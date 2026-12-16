import pyttsx3
import threading

class VoiceAssistant:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.setup_samantha_voice()
    
    def setup_samantha_voice(self):
        """Configure voice to use Samantha"""
        try:
            voices = self.engine.getProperty('voices')
            
            # Look for Samantha voice
            for voice in voices:
                if 'samantha' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    print("✅ Voice set to Samantha")
                    return
            
            # If Samantha not found, use first available voice
            if voices:
                self.engine.setProperty('voice', voices[0].id)
                print("✅ Using default voice (Samantha not found)")
            
            # Set voice properties
            self.engine.setProperty('rate', 180)
            self.engine.setProperty('volume', 0.9)
            
        except Exception as e:
            print(f"⚠️ Voice setup error: {e}")
            self.engine.setProperty('rate', 180)
            self.engine.setProperty('volume', 0.9)
    
    def speak(self, text, wait=False):
        """Speak text with current voice"""
        def _speak():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                print(f"🚫 Speech error: {e}")
        
        if wait:
            _speak()
        else:
            thread = threading.Thread(target=_speak)
            thread.daemon = True
            thread.start()

# Create global instance
assistant = VoiceAssistant()

def speak(text, wait=False):
    """Main speak function"""
    assistant.speak(text, wait)