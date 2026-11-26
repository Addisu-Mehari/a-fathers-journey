# System Architecture — A Father's Journey

## 1. Overview

A Father's Journey uses a modular Python pipeline to transform a structured storyboard into a short AI-assisted film.

The storyboard acts as the central source of truth. Each pipeline module performs a specific production task.

## 2. Architecture Diagram

```text
                 storyboard.json
                       |
                       v
              Storyboard Loader
                       |
                       v
              Schema Validation
                       |
                       v
                Prompt Manager
                       |
                       v
              Visual Generation
             (Cloudflare FLUX)
                       |
                       v
                Keyframe Images
                       |
                       v
                 Video Editor
                  (FFmpeg)
                       |
                       v
                Scene Videos
                       |
                       v
                Video Assembly
                       |
                       v
              Narration + Subtitles
                       |
                       v
               Final Film Exports
                /             \
          Horizontal         Vertical
            16:9                9:16
```

## 3. Main Components

| Component | Responsibility |
|---|---|
| `read_storyboard.py` | Loads the storyboard JSON |
| `storyboard_utils.py` | Calculates scene count and duration |
| `validate_storyboard.py` | Validates storyboard against JSON Schema |
| `prompt_manager.py` | Exports visual prompts |
| `image_generator.py` | Generates images using Cloudflare FLUX |
| `narration_generator.py` | Generates Amharic narration using Gemini |
| `subtitle_generator.py` | Creates English SRT subtitles |
| `video_editor.py` | Converts images into moving video scenes |
| `assemble_video.py` | Combines scene videos |
| `audio_mixer.py` | Adds narration and subtitles |
| `run_logger.py` | Records pipeline execution information |

## 4. Data Flow

1. The storyboard is loaded from `storyboard.json`.
2. The JSON Schema validates its structure.
3. Visual prompts are exported.
4. Cloudflare FLUX generates scene images.
5. FFmpeg creates horizontal and vertical scene videos.
6. Scene videos are assembled into complete films.
7. Gemini generates synthetic Amharic narration.
8. English subtitles are generated as an SRT file.
9. FFmpeg combines narration and subtitles with the videos.
10. Final exports are saved in `outputs/final/`.

## 5. Configuration and Security

API credentials are stored in a local `.env` file and excluded from Git using `.gitignore`.

Generated media and temporary cache files are kept outside the source-code repository.

## 6. Logging

Pipeline executions are recorded in `runs.jsonl`, including:

- Run identifier
- Timestamp
- Execution status
- Model name
- Generation parameters
- Execution time
- Recorded cost

Cost values must be updated using actual provider usage or billing information.

## 7. Limitations

- AI-generated visuals may not perfectly represent the intended scenes.
- Synthetic Amharic narration may have pronunciation limitations.
- English subtitle timing is currently based on manually defined intervals and may not perfectly synchronize with speech.
- Video generation currently uses still images with simulated camera movement rather than generated motion footage.

## 8. Reproducibility

The storyboard, schema, prompts, Python modules, configuration template, and documentation provide the foundation for reproducing the production workflow.