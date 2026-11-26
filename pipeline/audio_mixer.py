
import subprocess
from pathlib import Path


def add_narration_and_subtitles(project_folder, format_name):
    video_file = (
        project_folder
        / "outputs"
        / "final"
        / f"fathers_journey_{format_name}.mp4"
    )

    narration_file = (
        project_folder / "outputs" / "audio" / "narration_am.wav"
    )

    subtitle_file = (
        project_folder / "outputs" / "audio" / "subtitles_en.srt"
    )

    output_file = (
        project_folder
        / "outputs"
        / "final"
        / f"fathers_journey_{format_name}_subtitled.mp4"
    )

    for required_file in [video_file, narration_file, subtitle_file]:
        if not required_file.exists():
            raise FileNotFoundError(
                f"Required file not found: {required_file}"
            )

    subtitle_filter = (
        "subtitles=filename=outputs/audio/subtitles_en.srt:"
        "force_style='FontName=Arial,FontSize=24,"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
        "BorderStyle=1,Outline=2,Shadow=1,Alignment=2,MarginV=45'"
    )

    command = [
        "ffmpeg",
        "-y",
        "-i", str(video_file),
        "-i", str(narration_file),
        "-vf", subtitle_filter,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "22",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(output_file)
    ]

    subprocess.run(
        command,
        check=True,
        cwd=str(project_folder)
    )

    print(f"SUCCESS: Created {output_file}")


def main():
    project_folder = Path(__file__).resolve().parent.parent

    add_narration_and_subtitles(project_folder, "horizontal")
    add_narration_and_subtitles(project_folder, "vertical")

    print("\nBoth subtitled versions are ready.")


if __name__ == "__main__":
    main()
