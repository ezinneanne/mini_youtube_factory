import json
import os
import random
# Ensure you are using moviepy < 2.0
from moviepy.editor import * 

def assemble_video(project_id: str) -> bool:
    print(f"🎬 Assembling video for: {project_id}")
    project_path = os.path.join("projects", project_id)
    
    # --- 1. Load Voiceover ---
    voice_path = os.path.join(project_path, "voiceover.wav")
    if not os.path.exists(voice_path):
        print("❌ Voiceover not found. Run 'voice' command first.")
        return False
        
    audio_clip = AudioFileClip(voice_path)
    video_duration = audio_clip.duration
    
    # --- 2. Load Images (JPG or PNG) ---
    # Updated to find both formats to be safe
    image_files = sorted([
        f for f in os.listdir(project_path) 
        if (f.endswith(".png") or f.endswith(".jpg")) and f.startswith("image_")
    ])
    
    if not image_files:
        print("❌ No images found. Run 'visuals' command first.")
        return False
        
    print(f"Found {len(image_files)} images for {video_duration:.2f}s of audio.")
    duration_per_image = video_duration / len(image_files)
    
    # --- 3. Create Video Clips ---
    clips = []
    for img in image_files:
        clip = ImageClip(os.path.join(project_path, img))
        clip = clip.set_duration(duration_per_image)
        clip = clip.resize(height=1080)
        clip = clip.set_position("center")
        clips.append(clip)
        
    # Stitch images together
    final_video = concatenate_videoclips(clips, method="compose")
    
    # --- 4. Add Audio (Voice + Background Music) ---
    music_folder = "stock_music"
    final_audio = audio_clip # Default to just voice
    
    if os.path.exists(music_folder):
        music_files = [f for f in os.listdir(music_folder) if f.endswith(('.mp3', '.wav'))]
        
        if music_files:
            # Pick a random track
            music_filename = random.choice(music_files)
            music_path = os.path.join(music_folder, music_filename)
            print(f"🎵 Adding background music: {music_filename}")
            
            try:
                music_clip = AudioFileClip(music_path)
                
                # 1. Loop the music to match video duration
                # 2. Lower volume to 10% (0.1) so voice is clear
                music_clip = afx.audio_loop(music_clip, duration=video_duration)
                music_clip = music_clip.volumex(0.1)
                
                # Mix Voice and Music
                final_audio = CompositeAudioClip([audio_clip, music_clip])
            except Exception as e:
                print(f"⚠️ Error adding music: {e}")
        else:
            print("⚠️ No music files found in 'stock_music' folder.")
    else:
        print("⚠️ 'stock_music' folder does not exist. Skipping music.")

    # Set the mixed audio to the video
    final_video = final_video.set_audio(final_audio)
    
    # --- 5. Render ---
    output_path = os.path.join(project_path, "final_video.mp4")
    print("Rendering... (This takes time)")
    
    # Using the Windows-safe audio settings
    final_video.write_videofile(
        output_path, 
        fps=24, 
        codec="libx264", 
        audio_codec="libmp3lame",
        temp_audiofile="temp-audio.mp3", 
        remove_temp=True
    )
    
    # --- Update Status ---
    status_path = os.path.join(project_path, "status.json")
    status_data = {"id": project_id}

    if os.path.exists(status_path):
        try:
            with open(status_path, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if content:
                    status_data = json.loads(content)
        except:
            pass
    
    status_data["status"] = "VIDEO_REVIEW"
    
    with open(status_path, "w", encoding="utf-8") as f:
        json.dump(status_data, f, indent=4)
        
    print(f"✅ Final video saved: {output_path}")
    return True