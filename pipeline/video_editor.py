
import subprocess
from pathlib import Path

from pipeline.read_storyboard import load_storyboard


FPS = 24
DURATION = 9.06



def create_scene_video(image_path, output_path, width, height):
    """Create a cinematic video while preserving the complete image."""

    image_path = Path(image_path)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    total_frames = FPS * DURATION

    filter_complex = (
        f"[0:v]split=2[bg][fg];"
        f"[bg]scale={width}:{height}:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},boxblur=25:10[background];"
        f"[fg]scale={width}:{height}:force_original_aspect_ratio=decrease[foreground];"
        f"[background][foreground]overlay=(W-w)/2:(H-h)/2,"
        f"zoompan=z='min(zoom+0.0005,1.08)':"
        f"x='iw/2-(iw/zoom/2)':"
        f"y='ih/2-(ih/zoom/2)':"
        f"d={total_frames}:s={width}x{height}:fps={FPS},"
        f"setsar=1,format=yuv420p[v]"
    )

    command = [
        "ffmpeg", "-y",
        "-loop", "1",
        "-i", str(image_path),
        "-filter_complex", filter_complex,
        "-map", "[v]",
        "-t", str(DURATION),
        "-an",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-crf", "23",
        str(output_path)
    ]

    subprocess.run(command, check=True)

    print(f"SUCCESS: {output_path.name}")



def create_all_scene_videos():
    """Generate all scenes in horizontal and vertical formats."""

    project_folder = Path(__file__).resolve().parent.parent
    storyboard = load_storyboard()

    if storyboard is None:
        return

    formats = {
        "horizontal": (1920, 1080),
        "vertical": (1080, 1920)
    }

    for format_name, dimensions in formats.items():

        width, height = dimensions

        print(f"\nGenerating {format_name} videos...")

        for shot in storyboard["shots"]:

            scene_id = shot["id"]

            image_path = (
                project_folder
                / "outputs"
                / "keyframes"
                / f"scene_{scene_id:02d}.png"
            )

            if not image_path.exists():
                print(f"WARNING: Missing image for scene {scene_id}")
                continue

            output_path = (
                project_folder
                / "outputs"
                / "videos"
                / format_name
                / f"scene_{scene_id:02d}.mp4"
            )

            if output_path.exists():
                print(f"SKIPPED: {output_path.name}")
                continue

            print(f"Rendering scene {scene_id}...")

            try:
                create_scene_video(
                    image_path,
                    output_path,
                    width,
                    height
                )
            except subprocess.CalledProcessError as error:
                print(f"FAILED: Scene {scene_id}: {error}")

    print("\nALL SCENE VIDEO GENERATION FINISHED.")


if __name__ == "__main__":
    create_all_scene_videos()
