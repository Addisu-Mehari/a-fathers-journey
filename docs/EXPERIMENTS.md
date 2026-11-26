# Experiments — A Father's Journey

## 1. Objective

Explore how different AI tools and production techniques can support short-film creation using a reproducible Python pipeline.

## 2. Experiments and Observations

| No. | Experiment | Observation / Result |
|---|---|---|
| 1 | Gemini for Amharic narration | Successfully generated synthetic narration |
| 2 | Voice selection: Kore | Voice sounded female |
| 3 | Voice selection: Charon | Preferred voice for the storytelling |
| 4 | Cloudflare FLUX image generation | Generated visual keyframes |
| 5 | FLUX generation steps | Increased from 4 to 8 |
| 6 | Image cropping | Initial layout cropped important visual content |
| 7 | Blurred background and foreground overlay | Preserved the complete image |
| 8 | FFmpeg zoompan | Added simulated camera movement |
| 9 | Horizontal and vertical exports | Generated both aspect ratios |
| 10 | Fixed-interval English subtitles | Produced subtitles, but timing drifted from narration |

## 3. Lessons Learned

- Voice selection significantly affects the emotional character of narration.
- Image composition must account for different video aspect ratios.
- FFmpeg can create motion effects from static images.
- Modular Python code makes debugging and production easier.
- Subtitle timing requires alignment with actual speech rather than equal scene intervals.

## 4. Future Improvements

- Implement automatic Amharic speech recognition and subtitle alignment.
- Experiment with AI-generated video footage.
- Improve visual consistency across scenes.
- Add automated media-quality checks.
- Improve cost tracking and generation caching.

## 5. Reporting Integrity

The observations above describe experiments conducted during development. No numerical quality improvements or performance gains are claimed without measurements.