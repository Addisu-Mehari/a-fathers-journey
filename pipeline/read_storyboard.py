import json
from pathlib import Path
from pipeline.storyboard_utils import get_scene_count

def load_storyboard():
    project_folder = Path(__file__).resolve().parent.parent
    storyboard_file = project_folder / "storyboard.json"

    try:
        with open(storyboard_file, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("ERROR: Storyboard file not found!")
        return None

    except json.JSONDecodeError:
        print("ERROR: Storyboard contains invalid JSON!")
        return None