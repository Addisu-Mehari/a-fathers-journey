
from pathlib import Path


SUBTITLES = [
    (0, 9, "My story began when I was only five months old."),
    (9, 18, "My parents separated, and my father left for Sudan."),
    (18, 27, "I grew up with my grandmother, without knowing my father."),
    (27, 36, "I struggled with my education. I needed guidance and support."),
    (36, 45, "Years later, while I was in preparatory school, my father returned home sick."),
    (45, 54, "I spent two months with him before he died. I cared for him after school, and I loved him deeply."),
    (54, 63, "Near the end of his life, my father regretted not being there for me. He gave me advice I would never forget."),
    (63, 72, "An egg can walk, one step at a time. His words taught me patience and gradual progress."),
    (72, 81, "I went to university, improved, and found a good job. Today, I dream of becoming an AI engineer."),
]


def format_timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    remaining_seconds = int(seconds % 60)
    milliseconds = int(round((seconds - int(seconds)) * 1000))

    if milliseconds == 1000:
        remaining_seconds += 1
        milliseconds = 0

    return (
        f"{hours:02}:"
        f"{minutes:02}:"
        f"{remaining_seconds:02},"
        f"{milliseconds:03}"
    )


def create_subtitles():
    project_folder = Path(__file__).resolve().parent.parent

    output_folder = project_folder / "outputs" / "audio"
    output_folder.mkdir(parents=True, exist_ok=True)

    subtitle_file = output_folder / "subtitles_en.srt"

    with open(subtitle_file, "w", encoding="utf-8") as file:
        for index, (start, end, text) in enumerate(SUBTITLES, start=1):
            file.write(f"{index}\n")
            file.write(
                f"{format_timestamp(start)} --> "
                f"{format_timestamp(end)}\n"
            )
            file.write(text + "\n\n")

    print(f"SUCCESS: Subtitles created at {subtitle_file}")


if __name__ == "__main__":
    create_subtitles()
