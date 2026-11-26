
import subprocess
from pathlib import Path

from pipeline.read_storyboard import load_storyboard


def assemble_format(project_folder, format_name, shots):
    """Combine all scene clips into one continuous video."""

    video_folder = (
        project_folder / "outputs" / "videos" / format_name
    )

    output_folder = project_folder / "outputs" / "final"
    output_folder.mkdir(parents=True, exist_ok=True)

    concat_file = video_folder / "concat_list.txt"

    video_files = []

    for shot in shots:
        scene_id = shot["id"]

        video_path = video_folder / f"scene_{scene_id:02d}.mp4"

        if not video_path.exists():
            raise FileNotFoundError(
                f"Missing video: {video_path}"
            )

        video_files.append(video_path)

    # Create FFmpeg concat list
    with open(concat_file, "w", encoding="utf-8") as file:
        for video_path in video_files:
            safe_path = video_path.resolve().as_posix()
            file.write(f"file '{safe_path}'\n")

    output_path = (
        output_folder / f"fathers_journey_{format_name}.mp4"
    )

    command = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file),
        "-c", "copy",
        str(output_path)
    ]

    subprocess.run(command, check=True)

    print(f"SUCCESS: {output_path}")
    return output_path


def main():
    project_folder = Path(__file__).resolve().parent.parent

    storyboard = load_storyboard()

    if storyboard is None:
        return

    shots = storyboard["shots"]

    assemble_format(project_folder, "horizontal", shots)
    assemble_format(project_folder, "vertical", shots)

    print("\nBOTH FILM VERSIONS ASSEMBLED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
