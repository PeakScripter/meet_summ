import os
from dotenv import load_dotenv

# Try to load .env file, but don't fail if there are issues
try:
    load_dotenv()
except Exception as e:
    print(f"Warning: Could not load .env file: {e}")
    print("Using default configuration...")

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    PORT = int(os.getenv("PORT", 8000))
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"
    
    # Audio settings
    SAMPLE_RATE = 16000
    CHUNK_SIZE = 1024
    CHANNELS = 1
    
    # Meeting settings
    MAX_MEETING_DURATION = 3600  # 1 hour in seconds
    SUMMARIZATION_INTERVAL = 300  # 5 minutes in seconds
