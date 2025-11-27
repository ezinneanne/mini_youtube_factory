import google.generativeai as genai
import os
import json
import requests
import math
from config import GEMINI_API_KEY, STABILITY_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def generate_images(project_id: str) -> bool:
    print(f"🎨 Generating visuals for: {project_id}")
    project_path = os.path.join("projects", project_id)
    script_path = os.path.join(project_path, "script.txt")
    
    if not os.path.exists(script_path):
        print("❌ Script not found.")
        return False

    with open(script_path, "r", encoding="utf-8") as f:
        script_text = f.read()

    # --- Estimate number of images ---
    num_images = max(5, math.ceil(len(script_text) / 300))
    print(f"📊 Script is {len(script_text)} chars. Generating {num_images} image prompts.")

    # --- Prompt cache files ---
    prompt_txt_path = os.path.join(project_path, "image_prompts.txt")
    prompt_md_path = os.path.join(project_path, "image_prompts.md")

    # ============================================================
    # 🔵 STEP 1 — CHECK IF PROMPTS ALREADY EXIST (CACHE)
    # ============================================================
    if os.path.exists(prompt_txt_path):
        print("📁 Cached prompts found. Loading from file instead of Gemini...")

        with open(prompt_txt_path, "r", encoding="utf-8") as f:
            prompts = [line.strip() for line in f.readlines() if line.strip()]

        print(f"🔁 Loaded {len(prompts)} prompts from cache.")
    else:
        # ============================================================
        # 🔵 STEP 2 — GENERATE PROMPTS WITH GEMINI
        # ============================================================
        model = genai.GenerativeModel('gemini-2.5-flash')
        prompt = f"""
        You are an AI Visual Director.
        The script below is for a video. Generate {num_images} distinct image prompts 
        that visualize the narrative flow.

        Style: Cinematic, 8k, photorealistic, dramatic lighting, highly detailed.

        OUTPUT FORMAT:
        Return ONLY a JSON list of strings.

        SCRIPT:
        {script_text[:10000]}
        """

        try:
            response = model.generate_content(prompt)
            clean_text = response.text.strip()

            start = clean_text.find("[")
            end = clean_text.rfind("]")

            if start == -1 or end == -1:
                print("❌ Failed to parse JSON prompt list from Gemini.")
                return False

            prompts = json.loads(clean_text[start:end + 1])

        except Exception as e:
            print(f"❌ Gemini Error: {e}")
            return False

        # ============================================================
        # 🔵 STEP 3 — SAVE PROMPTS TO FILE (TXT + MD)
        # ============================================================
        try:
            # Save .txt version
            with open(prompt_txt_path, "w", encoding="utf-8") as f:
                for p in prompts:
                    f.write(p + "\n")

            # Save .md version
            with open(prompt_md_path, "w", encoding="utf-8") as f:
                f.write("# Image Prompts\n\n")
                for i, p in enumerate(prompts, 1):
                    f.write(f"### Prompt {i}\n")
                    f.write(f"{p}\n\n")

            print(f"💾 Saved prompts to {prompt_txt_path} and {prompt_md_path}")

        except Exception as e:
            print(f"❌ Error saving prompts: {e}")
            return False

        # ============================================================
    # 🔵 STEP 4 — GENERATE IMAGES WITH STABILITY AI (FINAL FIX)
    # ============================================================
    api_url = "https://api.stability.ai/v2beta/stable-image/generate/sd3"

    saved_count = 0

    for i, p in enumerate(prompts):
        print(f"🖼️ Generating image {i+1}/{len(prompts)}")

        data = {
            "prompt": p,
            "aspect_ratio": "16:9",
            "output_format": "png"
        }

        headers = {
            "Authorization": f"Bearer {STABILITY_API_KEY}",
            "Accept": "image/*"
        }

        # Stability SD3 requires a file field, even if empty.
        files = {
            "none": ("none.txt", b"")
        }

        try:
            img_response = requests.post(
                api_url,
                headers=headers,
                data=data,
                files=files,        # <-- CRITICAL FIX
                timeout=90
            )

            if img_response.status_code != 200:
                print(f"⚠️ Stability API error: {img_response.text}")
                continue

            # Save image bytes
            file_name = f"image_{i:03d}.png"
            save_path = os.path.join(project_path, file_name)

            with open(save_path, "wb") as f:
                f.write(img_response.content)

            saved_count += 1

        except Exception as e:
            print(f"⚠️ Error generating image: {e}")


    # --- Update project status ---
    status_path = os.path.join(project_path, "status.json")

    if os.path.exists(status_path):
        with open(status_path, "r", encoding="utf-8") as f:
            status = json.load(f)
        status["status"] = "VISUALS_DONE"
        with open(status_path, "w", encoding="utf-8") as f:
            json.dump(status, f, indent=4)

    return True
