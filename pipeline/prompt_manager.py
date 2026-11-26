
import json
from pathlib import Path


def export_visual_prompts(storyboard):
    # Locate project folder
    project_folder = Path(__file__).resolve().parent.parent

    # Create output folder
    output_folder = project_folder / "outputs" / "keyframes"
    output_folder.mkdir(parents=True, exist_ok=True)

    # Prepare prompts for every scene
    prompts = []

    for shot in storyboard["shots"]:
        scene = {
            "id": shot["id"],
            "title": shot["title"],
            "duration_seconds": shot["duration_seconds"],
            "visual_prompt": shot["visual_prompt"],
            "motion_prompt": shot["motion_prompt"]
        }

        prompts.append(scene)

    # Save prompts as JSON
    output_file = output_folder / "prompts.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(prompts, file, ensure_ascii=False, indent=4)

    print(f"SUCCESS: Visual prompts exported to {output_file}")

    return output_file
