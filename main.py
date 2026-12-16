import os
import re
import subprocess
import urllib.parse
import webbrowser

import pyautogui

from speech_input import listen_command, listen_wake_word
from speech_output import speak
from ai_processor import process_command_with_ai

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# -------------------------------------------------------------
# Predefined Mac apps  (voice name -> macOS app name)
# -------------------------------------------------------------
APPS = {
    "chrome": "Google Chrome",
    "notes": "Notes",
    "safari": "Safari",
    "photos": "Photos",
    "mail": "Mail",
    "facetime": "FaceTime",
    "messages": "Messages",
    "terminal": "Terminal",
    "calendar": "Calendar",
    "contacts": "Contacts",
    "reminders": "Reminders",
    "music": "Music",
    "calculator": "Calculator",
    "system preferences": "System Settings",
    "system settings": "System Settings",
    "dictionary": "Dictionary",
    "preview": "Preview",
    "finder": "Finder",
    "app store": "App Store",
    "zoom": "zoom.us",
    "whatsapp": "WhatsApp",
    "spotify": "Spotify",
    "slack": "Slack",
    "microsoft teams": "Microsoft Teams",
    "telegram": "Telegram",
    "discord": "Discord",
    "vscode": "Visual Studio Code",
    "vs code": "Visual Studio Code",
    "visual studio code": "Visual Studio Code",
    "sublime": "Sublime Text",
    "pycharm": "PyCharm",
    "intellij": "IntelliJ IDEA",
    "xcode": "Xcode",
    "postman": "Postman",
    "figma": "Figma",
    "notion": "Notion",
    "obsidian": "Obsidian",
    "onenote": "Microsoft OneNote",
    "excel": "Microsoft Excel",
    "word": "Microsoft Word",
    "powerpoint": "Microsoft PowerPoint",
    "google drive": "Google Drive",
    "dropbox": "Dropbox",
    "vlc": "VLC",
    "android studio": "Android Studio",
}

EXIT_COMMANDS = {
    "exit", "quit", "stop", "bye", "bye bye", "goodbye",
    "see you", "that's all", "thats all", "stop listening",
}

BRIGHTNESS_UP = {"increase brightness", "brightness up", "turn up brightness", "raise brightness"}
BRIGHTNESS_DOWN = {"decrease brightness", "brightness down", "turn down brightness", "lower brightness"}
VOLUME_UP = {"increase volume", "volume up", "turn up volume", "raise volume"}
VOLUME_DOWN = {"decrease volume", "volume down", "turn down volume", "lower volume"}
MUTE = {"mute", "mute volume"}
UNMUTE = {"unmute", "unmute volume"}
SCREENSHOT = {"screenshot", "take screenshot"}
COPY = {"copy", "copy this", "copy that", "copy it"}
PASTE = {"paste", "paste it", "paste here"}
SELECT_ALL = {"select all"}


def normalize(command):
    """Lowercase and drop filler words so 'take a screenshot please' == 'take screenshot'."""
    command = re.sub(r"\b(please|the|a)\b", "", command.lower())
    return re.sub(r"\s+", " ", command).strip()


# -------------------------------------------------------------
# Open applications
# -------------------------------------------------------------
def open_application(app_name):
    result = subprocess.run(["open", "-a", app_name], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"✅ Opened {app_name}")
        speak(f"Opening {app_name}")
    else:
        print(f"⚠️ Could not open {app_name}: {result.stderr.strip()}")
        speak(f"Sorry, I couldn't open {app_name}")


# -------------------------------------------------------------
# System control commands (macOS)
# -------------------------------------------------------------
def perform_system_command(command):
    cmd = normalize(command)

    if cmd in BRIGHTNESS_UP:
        speak("Increasing brightness")
        subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 144'])
        return True

    if cmd in BRIGHTNESS_DOWN:
        speak("Decreasing brightness")
        subprocess.run(["osascript", "-e", 'tell application "System Events" to key code 145'])
        return True

    if cmd in VOLUME_UP:
        speak("Increasing volume")
        subprocess.run(["osascript", "-e",
                        "set volume output volume ((output volume of (get volume settings)) + 10)"])
        return True

    if cmd in VOLUME_DOWN:
        speak("Decreasing volume")
        subprocess.run(["osascript", "-e",
                        "set volume output volume ((output volume of (get volume settings)) - 10)"])
        return True

    if cmd in UNMUTE:
        speak("Unmuting volume")
        subprocess.run(["osascript", "-e", "set volume without output muted"])
        return True

    if cmd in MUTE:
        speak("Muting volume")
        subprocess.run(["osascript", "-e", "set volume with output muted"])
        return True

    if cmd in SCREENSHOT:
        speak("Taking screenshot")
        i = 1
        while os.path.exists(os.path.join(BASE_DIR, f"screenshot_{i}.png")):
            i += 1
        filename = f"screenshot_{i}.png"
        pyautogui.screenshot(os.path.join(BASE_DIR, filename))
        speak(f"Screenshot saved as {filename}")
        return True

    if cmd in COPY:
        speak("Copying")
        pyautogui.hotkey("command", "c")
        return True

    if cmd in PASTE:
        speak("Pasting")
        pyautogui.hotkey("command", "v")
        return True

    if cmd in SELECT_ALL:
        speak("Selecting all")
        pyautogui.hotkey("command", "a")
        return True

    return False


# -------------------------------------------------------------
# Handle one command. Returns False when the assistant should exit.
# -------------------------------------------------------------
def handle_command(command):
    command_lower = command.lower().strip()

    # Exit
    if command_lower in EXIT_COMMANDS:
        speak("Goodbye Vaishnavi!")
        return False

    # Weather
    if "weather" in command_lower:
        webbrowser.open("https://weather.com")
        speak("I've opened the weather website.")
        return True

    # System controls
    if perform_system_command(command_lower):
        return True

    # Open app or website
    if command_lower.startswith("open "):
        target = command_lower[5:].strip()

        for key, app in APPS.items():
            if target == key or target.startswith(key + " "):
                open_application(app)
                return True

        if target:
            site = target.replace(" ", "")
            if "." not in site:
                site += ".com"
            webbrowser.open(f"https://{site}")
            speak(f"Opening {site}")
            return True

    # Google search
    match = re.match(r"^(?:search|google)\s+(?:for\s+)?(.+)$", command_lower)
    if match:
        query = match.group(1).strip()
        webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote_plus(query)}")
        speak(f"Searching Google for {query}")
        return True

    # Type text (keeps original capitalisation)
    if command_lower.startswith("type "):
        text_to_type = command[5:].strip()
        if text_to_type:
            speak(f"Typing {text_to_type}")
            pyautogui.write(text_to_type, interval=0.05)
            return True

    # AI fallback
    speak(process_command_with_ai(command))
    return True


# -------------------------------------------------------------
# Main program
# -------------------------------------------------------------
def main():
    speak("Say 'Hey Vaishnavi' to activate me.")

    while True:
        if listen_wake_word():
            speak("Hi Vaishnavi, I'm ready. What do you want to do?")
            break

    while True:
        try:
            command = listen_command()

            if not command:
                continue  # silence or not understood: keep listening quietly

            print(f"🗣 You said: {command}")

            if not handle_command(command):
                break

        except KeyboardInterrupt:
            speak("Goodbye Vaishnavi!")
            break
        except Exception as e:
            print(f"Error: {e}")
            speak("Something went wrong.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")
