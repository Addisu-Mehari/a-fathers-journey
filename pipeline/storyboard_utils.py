
def get_scene_count(storyboard):
    return len(storyboard["shots"])


def calculate_film_duration(storyboard):
    project = storyboard["project"]
    end_card = storyboard["end_card"]

    scene_count = len(storyboard["shots"])
    shot_duration = project["shot_duration_seconds"]
    end_card_duration = end_card["duration_seconds"]

    total_duration = (scene_count * shot_duration) + end_card_duration

    return total_duration
