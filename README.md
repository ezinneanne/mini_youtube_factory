# 🎬 mini_youtube_factory  
A lightweight, modular, automation-powered system for generating YouTube videos using scripted workflows.  
It handles script generation, image creation, voiceover generation, video editing, and final export.

This project is ideal for creators who want to automate their YouTube Shorts or long-form video production.

---

## 🚀 Features

- **Project-based workflow**  
  Each video lives inside its own folder under `projects/`.

- **Script Generation**  
  Creates scripts using an AI text model.

- **Voice Generation**  
  Produces voiceovers through a text-to-speech engine.

- **Visual Generation**  
  Turns scripts into image prompts and generated visuals.

- **Editing Module**  
  Compiles visuals + audio + background music into a final MP4.

- **Stock Music Integration**  
  Add soundtracks inside `stock_music/` and they will be mixed automatically.

- **Modular Architecture**  
  Organized into well-structured modules:
  - `script_module.py`
  - `voice_module.py`
  - `visual_module.py`
  - `edit_module.py`
  - `upload_module.py`

---

## 📁 Project Structure
```bash
mini_youtube_factory/
│
├── main.py
├── config.py 
├── requirements.txt
├── .gitignore
│
├── script_module.py
├── voice_module.py
├── visual_module.py
├── edit_module.py
├── upload_module.py
│
├── stock_music/
│ └── your_background_tracks_here.mp4
│
└── projects/
└── project_xxxxxx/
├── script.txt
├── image_000.jpg
├── image_001.jpg
├── voiceover.wav
├── finalvideo.mp4
├── title.txt
└── status.json
```

---

## 🛠 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/mini_youtube_factory.git
cd mini_youtube_factory
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Run the main script:

### For script generation

```bash
python main.py new "video-topic-name"
```

### For voiceover generation
```bash
python main.py voice "projectid"
```

### For visuals generation
```bash
python main.py visuals "projectid"
```

### For video editing
````bash
python main.py edit "projectid"
````

---

## Example Output
```bash
finalvideo.mp4  
script.txt  
voiceover.wav  
image_000.jpg  
image_001.jpg  
title.txt  
status.json  
```

---

## Contributing
Contributions are welcome!

You can help by improving:

- Code structure

- AI prompt engineering

- TTS/image model integrations

- Editing transitions

- Documentation

---

## License

MIT License — free for personal and commercial use.

---

## Support

If you find this project helpful, please ⭐ star the repo. It helps others discover the project!