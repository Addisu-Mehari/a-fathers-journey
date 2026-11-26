
import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv

from pipeline.read_storyboard import load_storyboard
from pipeline.storyboard_utils import (
    get_scene_count,
    calculate_film_duration
)
from pipeline.validate_storyboard import validate_storyboard
from pipeline.prompt_manager import export_visual_prompts
from pipeline.image_generator import generate_image
from pipeline.run_logger import log_run


def main():

    # 1. Load environment configuration
    project_folder = Path(__file__).resolve().parent
    load_dotenv(project_folder / ".env")

    gemini_api_key = os.getenv("GEMINI_API_KEY")

    if not gemini_api_key:
        print("ERROR: Gemini API key not found!")
        return

    print("Configuration loaded successfully.")

    # 2. Load storyboard
    storyboard = load_storyboard()

    if storyboard is None:
        return

    # 3. Validate storyboard
    if not validate_storyboard(storyboard):
        return

    # 4. Calculate film duration
    scene_count = get_scene_count(storyboard)
    actual_duration = calculate_film_duration(storyboard)
    declared_duration = storyboard["project"]["total_duration_seconds"]

    print("Total scenes:", scene_count)
    print("Actual duration:", actual_duration)
    print("Declared duration:", declared_duration)

    if actual_duration != declared_duration:
        print("ERROR: Film duration mismatch!")
        return

    if not 60 <= actual_duration <= 90:
        print("ERROR: Film duration must be 60–90 seconds!")
        return

    print("SUCCESS: Film duration checks passed.")

    # 5. Export visual prompts
    export_visual_prompts(storyboard)

    # 6. Record pipeline preparation
    log_run(
        status="storyboard_validated",
        model="not_started",
        parameters={"scene_count": scene_count},
        latency_seconds=0,
        cost_usd=0
    )

    # 7. Load visual prompts
    prompts_file = (
        project_folder / "outputs" / "keyframes" / "prompts.json"
    )

    with open(prompts_file, "r", encoding="utf-8") as file:
        prompts = json.load(file)

    # 8. Generate images for all scenes
    for scene in prompts:

        scene_id = scene["id"]

        image_path = (
            project_folder
            / "outputs"
            / "keyframes"
            / f"scene_{scene_id:02d}.png"
        )

        if image_path.exists():
            print(f"SKIPPED: Scene {scene_id} already exists.")
            continue

        print(f"Generating image for Scene {scene_id}...")

        start_time = time.perf_counter()

        try:
            generate_image(
                prompt=scene["visual_prompt"],
                output_path=image_path
            )

            latency = time.perf_counter() - start_time

            log_run(
                status="image_generated",
                model="@cf/black-forest-labs/flux-1-schnell",
                parameters={
                    "scene_id": scene_id,
                    "steps": 8
                },
                latency_seconds=round(latency, 3),
                cost_usd=0
            )

        except Exception as error:
            print(f"FAILED: Scene {scene_id}: {error}")

            log_run(
                status="image_generation_failed",
                model="@cf/black-forest-labs/flux-1-schnell",
                parameters={"scene_id": scene_id},
                latency_seconds=round(
                    time.perf_counter() - start_time, 3
                ),
                cost_usd=0
            )

    print("\nPIPELINE FINISHED.")


if __name__ == "__main__":
    main()
