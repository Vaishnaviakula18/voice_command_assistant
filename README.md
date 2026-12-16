# 🎙️ Voice Command Assistant

A hands-free, wake-word-activated voice assistant for **macOS**, built with Python. Say **"Hey Vaishnavi"** and control your Mac with your voice. Commands it doesn't recognise are answered by **Google Gemini**.

---

## ✨ Features

- 🗣️ **Wake word activation**: say "Hey Vaishnavi" or "Hi Vaishnavi"
- 🚀 **Open 40+ apps**: Chrome, Safari, VS Code, Slack, Spotify, Zoom, Notes and more
- 🌐 **Open any website by name**: "open youtube" opens youtube.com
- 🔍 **Google search by voice**: "search python tutorials"
- ⌨️ **Type by voice**: "type hello world" types into the active window
- 🔊 **System controls**: volume up/down, mute, brightness up/down
- 📸 **Screenshots**: saved automatically as `screenshot_1.png`, `screenshot_2.png`, and so on
- 📋 **Clipboard shortcuts**: copy, paste, select all
- 🌦️ **Weather**: opens weather.com
- 🤖 **AI fallback**: any other question goes to Google Gemini, which replies in 1-2 sentences
- 🔁 **Model fallback**: tries multiple Gemini models, fastest first, if one fails

---

## 📁 Project Structure

```
voice_command_assistant/
├── main.py             # Main program: command routing and system controls
├── speech_input.py     # Wake word and command listening (microphone)
├── speech_output.py    # Text-to-speech (Samantha voice)
├── ai_processor.py     # Google Gemini integration
├── requirements.txt    # Python dependencies
├── .env                # Your API key (NOT uploaded to GitHub)
├── .env.example        # Template for .env
├── .gitignore
└── README.md
```

---

## ✅ Requirements

- **macOS** (uses `open -a` and AppleScript, so it won't work on Windows or Linux)
- **Python 3.9 or newer**
- A working **microphone**
- An **internet connection** (speech recognition and Gemini both need it)
- A free **Google Gemini API key**

---

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/voice-command-assistant.git
cd voice-command-assistant
```

### 2. Install PortAudio (needed for PyAudio)

```bash
brew install portaudio
```

> Don't have Homebrew? Install it from [brew.sh](https://brew.sh).

### 3. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

> This also installs `pyobjc`, which `pyttsx3` needs on macOS.

### 5. Get a free Gemini API key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in and click **Create API key**
3. Copy the key

### 6. Create the `.env` file

In the project folder, create a file named `.env` and add:

```
GOOGLE_API_KEY=your_api_key_here
```

Optional: to force a specific Gemini model, add `GEMINI_MODEL=model-name` (see [available models](https://ai.google.dev/gemini-api/docs/models)).

> ⚠️ Never upload your `.env` file to GitHub. Make sure it's listed in `.gitignore`.

### 7. Grant macOS permissions

Go to **System Settings → Privacy & Security** and allow your **Terminal** (or VS Code / PyCharm, whichever you run the script from) under:

| Permission | Why it's needed |
|---|---|
| **Microphone** | To hear your voice |
| **Accessibility** | For typing, copy/paste and key presses |
| **Screen Recording** | For taking screenshots |

Restart the terminal after granting permissions.

### 8. Run the assistant

```bash
python main.py
```

---

## 🎤 How to Use

1. Run `python main.py`. The assistant says: *"Say 'Hey Vaishnavi' to activate me."*
2. Say **"Hey Vaishnavi"**. It replies: *"Hi Vaishnavi, I'm ready."*
3. Speak your command. The assistant keeps listening until you say **exit**.

### Example commands

| Say this | What happens |
|---|---|
| "Open Chrome" | Opens Google Chrome |
| "Open Spotify" | Opens Spotify |
| "Open youtube" | Opens youtube.com in your browser |
| "Search best laptops 2025" | Google search |
| "Type hello world" | Types the text in the active window |
| "Increase volume" / "Decrease volume" | Changes volume by 10 |
| "Mute" | Mutes the sound |
| "Increase brightness" / "Decrease brightness" | Changes screen brightness |
| "Take screenshot" | Saves `screenshot_N.png` in the project folder |
| "Copy" / "Paste" / "Select all" | Keyboard shortcuts |
| "Weather" | Opens weather.com |
| "Who is the Prime Minister of India?" | Answered by Gemini |
| "Exit" / "Bye" / "Stop" | Closes the assistant |

---

## 🛠️ Tech Stack

- **Python**
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/): speech to text (Google Web Speech API)
- [pyttsx3](https://pypi.org/project/pyttsx3/): text to speech
- [PyAudio](https://pypi.org/project/PyAudio/): microphone access
- [PyAutoGUI](https://pypi.org/project/PyAutoGUI/): keyboard and screenshot automation
- [google-genai](https://pypi.org/project/google-genai/): Gemini AI
- [python-dotenv](https://pypi.org/project/python-dotenv/): environment variables

---

## 🧩 Troubleshooting

**`pyaudio` fails to install**
Run `brew install portaudio` first, then `pip install pyaudio`.

**"I didn't catch that" keeps repeating**
Check that your microphone permission is enabled for your terminal, speak clearly, and reduce background noise.

**Typing, copy/paste or screenshots don't work**
Enable **Accessibility** and **Screen Recording** permissions for your terminal, then restart it.

**AI says "I can't access my AI functions"**
The Gemini model name may have been retired. Set `GEMINI_MODEL` in `.env` to a current model from the link above.

**AI replies "Please set up your free Google API key"**
Check that `.env` is in the same folder as `main.py` and contains `GOOGLE_API_KEY=...` with no spaces or quotes.

**Brightness commands don't work**
Brightness control uses keyboard key codes and may not work on all Mac models or external displays.

**Wake word isn't detected**
Say it clearly: "Hey Vaishnavi". Speech recognition needs an internet connection.

---

## 🔮 Future Improvements

- Custom wake word through a config file
- Cross-platform support (Windows and Linux)
- More system commands (Wi-Fi, Bluetooth, lock screen)
- Offline speech recognition

