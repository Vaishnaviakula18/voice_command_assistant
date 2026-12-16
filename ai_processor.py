import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Get your Google API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Gemini if key exists
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)
    print("✅ Google Gemini configured successfully!")

# 🎯 ALL WORKING MODELS (sorted by speed - fastest first)
WORKING_MODELS = [
    # Fastest models (under 1 second)
    'models/gemini-2.0-flash-lite-001',              # 0.82s ⚡
    'models/gemini-2.0-flash-lite',                  # 0.94s ⚡
    'models/gemini-2.0-flash-exp',                   # 0.94s ⚡
    'models/gemini-2.5-flash-lite-preview-06-17',    # 0.98s ⚡
    'models/gemini-2.0-flash-lite-preview',          # 0.95s ⚡
    'models/gemini-2.0-flash-lite-preview-02-05',    # 0.99s ⚡
    
    # Fast models (1-1.5 seconds)
    'models/gemini-2.0-flash-exp-image-generation',  # 1.00s 🚀
    'models/gemini-2.0-flash',                       # 1.15s 🚀
    'models/gemini-2.0-flash-001',                   # 1.19s 🚀
    'models/gemini-2.0-flash-thinking-exp',          # 1.13s 🚀
    'models/gemini-2.0-flash-thinking-exp-1219',     # 1.13s 🚀
    'models/gemini-2.5-flash',                       # 1.38s 🚀
    'models/gemini-2.0-flash-thinking-exp-01-21',    # 1.44s 🚀
    'models/gemini-2.5-flash-preview-05-20',         # 1.47s 🚀
    
    # Slower but powerful models
    'models/gemini-2.5-pro',                         # 2.94s 🐢
]

print(f"🎯 Loaded {len(WORKING_MODELS)} working models")
print(f"⚡ Fastest: {WORKING_MODELS[0]}")
print(f"🐢 Most capable: {WORKING_MODELS[-1]}")

def process_command_with_ai(command: str) -> str:
    """
    Send user command to Google Gemini using working models
    Returns AI response or error message
    """
    # Check if command is valid
    if not command or not isinstance(command, str):
        return "I didn't receive a valid command to process."
    
    if not GOOGLE_API_KEY:
        return "Please set up your free Google API key in the .env file."
    
    # Try all working models in order (fastest first)
    for model_name in WORKING_MODELS:
        try:
            print(f"🔧 Trying: {model_name}")
            model = genai.GenerativeModel(model_name)
            
            # Create a clear prompt for the voice assistant
            prompt = f"""You are a helpful voice assistant named "Assistant". 
            Respond clearly and concisely in 1-2 sentences maximum.
            User command: {command}"""
            
            response = model.generate_content(prompt)
            
            # Extract and clean the response
            ai_reply = response.text.strip()
            print(f"✅ Success with: {model_name}")
            print(f"🤖 AI reply: {ai_reply}")
            return ai_reply
            
        except Exception as e:
            error_msg = str(e)
            print(f"⚠️ {model_name} failed: {str(e)[:80]}...")
            continue
    
    # If all models failed
    return "Sorry, I can't access my AI functions right now. Please try again later."

# Test function to verify everything is working
def test_ai_processor():
    """Test the AI processor with a simple command"""
    print("\n🧪 Testing AI Processor with all working models...")
    test_command = "Hello, which model are you using right now?"
    result = process_command_with_ai(test_command)
    print(f"🧪 Final test result: {result}")
    return result

if __name__ == "__main__":
    # Run test when file is executed directly
    test_ai_processor()