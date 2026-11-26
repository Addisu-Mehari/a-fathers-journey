
import json
from pathlib import Path
from jsonschema import validate, ValidationError


def validate_storyboard(storyboard):
    # Locate project folder
    project_folder = Path(__file__).resolve().parent.parent

    # Locate schema file
    schema_file = project_folder / "schema" / "storyboard.schema.json"

    # Load schema
    with open(schema_file, "r", encoding="utf-8") as file:
        schema = json.load(file)

    try:
        # Compare storyboard against schema
        validate(instance=storyboard, schema=schema)

        print("SUCCESS: Storyboard is valid!")
        return True

    except ValidationError as error:
        print("ERROR: Storyboard is invalid.")
        print("Reason:", error.message)
        return False
