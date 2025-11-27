import os
from dotenv import load_dotenv
load_dotenv() # Loads keys from a .env file

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
STABILITY_API_KEY = os.getenv("STABILITY_API_KEY")

# Path to your Coqui TTS model (you'll download this once)
TTS_MODEL = "tts_models/en/ljspeech/tacotron2-DDC"