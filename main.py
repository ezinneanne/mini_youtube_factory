import typer
import shortuuid # pip install shortuuid
from script_module import generate_script
from voice_module import generate_voiceover
from visual_module import generate_images
from edit_module import assemble_video
from upload_module import upload_to_youtube

app = typer.Typer()

@app.command()
def new(topic: str):
    """Creates a new video project with a script."""
    project_id = f"project_{shortuuid.random(length=8)}"
    generate_script(topic, project_id)

@app.command()
def voice(project_id: str):
    """Generates voiceover for a project. RUN AFTER SCRIPT REVIEW."""
    generate_voiceover(project_id)

@app.command()
def visuals(project_id: str):
    """Generates images for a project. RUN AFTER AUDIO REVIEW."""
    generate_images(project_id)

@app.command()
def edit(project_id: str):
    """Assembles the final video. RUN AFTER VISUALS REVIEW."""
    assemble_video(project_id)

@app.command()
def upload(project_id: str):
    """Uploads the final video to YouTube. RUN AFTER VIDEO REVIEW."""
    upload_to_youtube(project_id)

if __name__ == "__main__":
    app()