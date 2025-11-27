import os
import json
import re
from TTS.api import TTS
from config import TTS_MODEL

def clean_script_for_speech(text: str) -> str:
    """
    Removes stage directions, visual cues, and actor names.
    """
    # Remove bold text like **Host:** or **Narrator:**
    text = re.sub(r'\*\*.*?\*\*', '', text)
    
    # Remove bracketed visuals like [Visual: A coffee cup]
    text = re.sub(r'\[.*?\]', '', text)
    
    # Remove parentheses like (excitedly) or (music fades)
    text = re.sub(r'\(.*?\)', '', text)
    
    # Clean up extra whitespace left behind
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def generate_voiceover(project_id: str) -> bool:
    print(f"🎤 Generating voiceover for: {project_id}")
    project_path = os.path.join("projects", project_id)
    script_path = os.path.join(project_path, "script.txt")
    output_path = os.path.join(project_path, "voiceover.wav")

    if not os.path.exists(script_path):
        print("❌ Script not found.")
        return False

    # --- Read & Clean ---
    with open(script_path, "r", encoding="utf-8") as f:
        raw_script = f.read()
    
    clean_script = clean_script_for_speech(raw_script)
    
    print(f"📝 Original length: {len(raw_script)} chars")
    print(f"🗣️ Cleaned length:  {len(clean_script)} chars")
    
    # --- TTS Generation ---
    # Using GPU if available, otherwise CPU
    print("⏳ Running Coqui TTS (This might take a while for long scripts)...")
    try:
        tts = TTS(model_name=TTS_MODEL, progress_bar=True, gpu=False)
        tts.tts_to_file(text=clean_script, file_path=output_path)
        
        # --- Update Status ---
        status_path = os.path.join(project_path, "status.json")
        if os.path.exists(status_path):
            with open(status_path, "r", encoding="utf-8") as f:
                status = json.load(f)
            status["status"] = "AUDIO_DONE"
            with open(status_path, "w", encoding="utf-8") as f:
                json.dump(status, f, indent=4)

        print(f"✅ Voiceover saved: {output_path}")
        return True
    except Exception as e:
        print(f"❌ TTS Error: {e}")
        return False