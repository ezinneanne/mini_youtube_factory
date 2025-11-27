import google.generativeai as genai
import os
import json
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def generate_script(topic: str, project_id: str) -> bool:
    print(f"Generating script for project: {project_id}")
    project_path = os.path.join("projects", project_id)
    os.makedirs(project_path, exist_ok=True)
    
    # --- Gemini Call ---
    # Using 1.5 Flash for stability and speed
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # --- THE UPGRADED "VIRAL" PROMPT ---
    prompt = f"""
    <role>
    You are an expert, viral YouTube scriptwriter for a "faceless" storytelling channel.
    Your writing style blends the suspense and pacing of top viral narrators with the clarity of a professional educator.
    Your tone should be: engaging, authoritative, emotional, and slightly mysterious.
    </role>

    <task>
    Write a **1500-word YouTube video script** based on this topic: "{topic}".
    </task>

    <structure>
    1. **Hook (0:00 - 0:15):** Start with an attention-grabbing 15-second hook that sparks curiosity or emotion.
    2. **Intro (0:15 - 1:00):** Briefly introduce the topic, build intrigue, and hint at the key takeaway.
    3. **Main Content (3 Sections):**
       - Section 1: Establish the background or key setup.
       - Section 2: Deliver the main insight, story, or twist.
       - Section 3: Conclude the narrative with a satisfying resolution or thought-provoking point.
    4. **Call to Action:** Encourage viewers to subscribe, like, and comment.
    </structure>

    <style>
    - Keep sentences **short, punchy, and rhythmic** — ideal for voiceovers.
    - Use **strong emotional language** and **storytelling devices** (cliffhangers, metaphors, curiosity gaps).
    - Avoid fluff, filler, or repetition.
    - Make it sound like it was written by a top viral YouTube narrator (e.g., "Did you know...?", "But here's where it gets interesting...").
    - **DO NOT** include stage directions like [Visuals] or (Music fades). Write ONLY the spoken word.
    </style>

    <formatting_rules>
    To ensure my software can read this, you MUST follow this exact format:
    1. Write the **TITLE** on the very first line.
    2. Write the text "###SCRIPT_START###" on the second line.
    3. Write the **BODY** of the script below that.
    4. Do NOT wrap the output in markdown code blocks (like ```json). Just raw text.
    </formatting_rules>

    Example Output:
    The Forgotten Genius of AI
    ###SCRIPT_START###
    In 1943, a quiet mathematician sat in his dimly lit office...
    """
    
    try:
        response = model.generate_content(prompt)
        text_output = response.text.strip()
        
        # --- ROBUST PARSING ---
        # We parse based on the separator, not JSON syntax.
        if "###SCRIPT_START###" in text_output:
            parts = text_output.split("###SCRIPT_START###")
            title = parts[0].strip().replace("Title:", "").replace("**", "").strip()
            script_body = parts[1].strip()
        else:
            # Fallback: Assume first line is title
            lines = text_output.split('\n')
            title = lines[0].strip()
            script_body = "\n".join(lines[1:]).strip()

        # --- Save Files ---
        with open(os.path.join(project_path, "title.txt"), "w", encoding="utf-8") as f:
            f.write(title)
            
        with open(os.path.join(project_path, "script.txt"), "w", encoding="utf-8") as f:
            f.write(script_body)
            
        # --- Set Status for Human Review ---
        status = {"id": project_id, "status": "SCRIPT_REVIEW", "topic": topic}
        with open(os.path.join(project_path, "status.json"), "w", encoding="utf-8") as f:
            json.dump(status, f, indent=4)
            
        print(f"✅ Script saved. Please review files in: {project_path}")
        return True

    except Exception as e:
        print(f"❌ Error generating script: {e}")
        return False