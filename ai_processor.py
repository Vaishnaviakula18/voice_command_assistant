import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
CUSTOM_MODEL = os.getenv("GEMINI_MODEL")  # optional override in .env

# Model names change often. Check https://ai.google.dev/gemini-api/docs/models
# and set GEMINI_MODEL in .env if the defaults stop working.
MODELS = [m for m in [CUSTOM_MODEL, "gemini-flash-latest", "gemini-flash-lite-latest"] if m]

client = None
if GOOGLE_API_KEY:
    client = genai.Client(api_key=GOOGLE_API_KEY)
    print("✅ Google Gemini configured successfully!")

PROMPT = (
    'You are a helpful voice assistant. '
    'Respond clearly and concisely in 1-2 sentences maximum.\n'
    'User command: '
)


def process_command_with_ai(command: str) -> str:
    """Send the command to Gemini. Returns the reply or an error message."""
    if not command or not isinstance(command, str):
        return "I didn't receive a valid command to process."

    if client is None:
        return "Please set up your free Google API key in the .env file."

    for model_name in MODELS:
        try:
            print(f"🔧 Trying: {model_name}")
            response = client.models.generate_content(
                model=model_name,
                contents=PROMPT + command,
            )
            reply = (response.text or "").strip()
            if reply:
                print(f"🤖 AI reply: {reply}")
                return reply
        except Exception as e:
            print(f"⚠️ {model_name} failed: {str(e)[:120]}")

    return "Sorry, I can't access my AI functions right now. Please try again later."


if __name__ == "__main__":
    print(process_command_with_ai("Hello, who are you?"))
