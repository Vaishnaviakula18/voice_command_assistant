import subprocess
import webbrowser
import time
import pyautogui  # <-- for brightness, volume, screenshot, copy/paste
from speech_input import listen_command, listen_wake_word
from ai_processor import process_command_with_ai
from speech_output import speak


# -------------------------------------------------------------
# FUNCTION: Open Applications
# -------------------------------------------------------------
def open_application(app_name):
    try:
        subprocess.run(["open", "-a", app_name])
        print(f"✅ Opened {app_name}")
        speak(f"Opening {app_name}")
    except Exception as e:
        print(f"⚠️ Could not open {app_name}: {e}")
        speak(f"Sorry, I couldn't open {app_name}")


import pyautogui
import subprocess
import os
from speech_output import speak

# -------------------------------------------------------------
# NEW SYSTEM CONTROL COMMANDS (MAC COMPATIBLE)
# -------------------------------------------------------------
def perform_system_command(command):

    # ---------------------------------------------------------
    # BRIGHTNESS CONTROL (Using AppleScript)
    # ---------------------------------------------------------
    if "increase brightness" in command:
        speak("Increasing brightness")
        subprocess.run([
            "osascript", "-e",
            'tell application "System Events" to key code 144'  # F2 key
        ])
        return True

    if "decrease brightness" in command:
        speak("Decreasing brightness")
        subprocess.run([
            "osascript", "-e",
            'tell application "System Events" to key code 145'  # F1 key
        ])
        return True


    # ---------------------------------------------------------
    # VOLUME CONTROL (AppleScript)
    # ---------------------------------------------------------
    if "increase volume" in command:
        speak("Increasing volume")
        subprocess.run(["osascript", "-e", "set volume output volume ((output volume of (get volume settings)) + 10)"])
        return True

    if "decrease volume" in command:
        speak("Decreasing volume")
        subprocess.run(["osascript", "-e", "set volume output volume ((output volume of (get volume settings)) - 10)"])
        return True

    if "mute" in command:
        speak("Muting volume")
        subprocess.run(["osascript", "-e", "set volume with output muted"])
        return True


    # ---------------------------------------------------------
    # TAKE SCREENSHOT (Works perfectly)
    # ---------------------------------------------------------
    if "take screenshot" in command or "screenshot" in command:
        speak("Taking screenshot")

        # Auto-increment screenshot name
        i = 1
        while os.path.exists(f"screenshot_{i}.png"):
            i += 1

        filename = f"screenshot_{i}.png"
        pyautogui.screenshot(filename)

        speak(f"Screenshot saved as {filename}")
        return True


    # ---------------------------------------------------------
    # COPY
    # ---------------------------------------------------------
    if "copy" in command:
        speak("Copying")
        pyautogui.hotkey("command", "c")
        return True

    # ---------------------------------------------------------
    # PASTE
    # ---------------------------------------------------------
    if "paste" in command:
        speak("Pasting")
        pyautogui.hotkey("command", "v")
        return True

    # ---------------------------------------------------------
    # SELECT ALL
    # ---------------------------------------------------------
    if "select all" in command:
        speak("Selecting all")
        pyautogui.hotkey("command", "a")
        return True

    return False


# -------------------------------------------------------------
# MAIN PROGRAM
# -------------------------------------------------------------
def main():

    # 🔥 Step 1 — Wake word only once
    speak("Say 'Hey Vaishnavi' to activate me.")
    
    while True:
        if listen_wake_word():
            speak("Hi Vaishnavi, I'm ready. What do you want to do?")
            break

    # 🔥 Step 2 — Main command loop
    while True:
        try:
            command = listen_command()

            if not command:
                speak("I didn't catch that. Please try again.")
                continue

            print(f"🗣 You said: {command}")
            command_lower = command.lower().strip()

            # Exit commands
            exit_commands = [
                "exit", "quit", "stop", "bye", 
                "goodbye", "see you", "that's all"
            ]
            if any(x in command_lower for x in exit_commands):
                speak("Goodbye Vaishnavi!")
                break

            # Weather
            if "weather" in command_lower:
                webbrowser.open("https://weather.com")
                speak("I've opened the weather website.")
                continue

            # 🔥 First check — SYSTEM CONTROL commands
            if perform_system_command(command_lower):
                continue

            # Predefined Mac apps
            simple_commands = {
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
                "system preferences": "System Preferences",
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
                "trash": "Trash"
            }

            # App opening
            matched = False
            for key, app in simple_commands.items():
                if f"open {key}" in command_lower:
                    open_application(app)
                    matched = True
                    break

# -------------------------------------------------------------
# 🌐 OPEN ANY WEBSITE BY NAME — WORKING VERSION
# -------------------------------------------------------------
            if not matched and command_lower.startswith("open "):

              site = command_lower.replace("open", "").strip()

    # user says: open google → convert to google.com
              if site:
                if "." not in site:
                 site = site.replace(" ", "")
                 site += ".com"

              try:
                 webbrowser.open(f"https://{site}")
                 speak(f"Opening {site}")
                 matched = True
                 continue
              except Exception as e:
                 print(f"⚠️ Website error: {e}")
                 speak("I couldn't open that website.")
                 matched = True
                 continue


# -------------------------------------------------------------
# 🔍 GOOGLE SEARCH FEATURE
# -------------------------------------------------------------
            if not matched and (command_lower.startswith("search ") or command_lower.startswith("google ")):

             query = command_lower.replace("search", "").replace("google", "").strip()

             if query:
                 url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
                 webbrowser.open(url)
                 speak(f"Searching Google for {query}")
                 matched = True
                 continue


# -------------------------------------------------------------
# ✏️ TYPE TEXT ANYWHERE — FIXED VERSION
# -------------------------------------------------------------
            if not matched and command_lower.startswith("type "):

               text_to_type = command_lower.replace("type", "").strip()

               if text_to_type:
                import pyautogui
                speak(f"Typing {text_to_type}")
                pyautogui.write(text_to_type, interval=0.05)
                matched = True
                continue


            # AI fallback
            if not matched:
                ai_reply = process_command_with_ai(command)
                speak(ai_reply)

            time.sleep(1)

        except KeyboardInterrupt:
            speak("Goodbye Vaishnavi!")
            break

        except Exception as e:
            print(f"Error: {e}")
            speak("Something went wrong.")
            continue


if __name__ == "__main__":
    main()
