# Failures and Lessons Learned

## 1. Python Module Import Error

**Problem:** `ModuleNotFoundError: No module named 'pipeline'`

**Cause:** Modules were executed directly instead of from the project root as Python package modules.

**Resolution:** Used commands such as `python -m pipeline.read_storyboard`.

## 2. Storyboard Validation and Code Issues

**Problem:** Initial Python code had indentation and execution errors.

**Resolution:** Corrected indentation and replaced problematic modules with clean implementations.

## 3. Gemini Speech Generation

**Problem:** Initial speech-generation request used an unsupported configuration field.

**Resolution:** Switched to the Gemini Interactions API.

## 4. API Authentication

**Problem:** Gemini returned an invalid API key error.

**Resolution:** Checked environment-variable loading and corrected the local configuration.

## 5. Voice Selection

**Problem:** The first selected voice did not match the desired storytelling style.

**Resolution:** Changed the voice to Charon.

## 6. Image Cropping

**Problem:** Generated images lost important content when converted into video dimensions.

**Resolution:** Used a blurred background and a foreground image overlay.

## 7. Subtitle Synchronization

**Problem:** English subtitles gradually drifted out of synchronization with Amharic narration.

**Cause:** Fixed subtitle intervals did not account for differences in spoken sentence lengths.

**Current status:** Known limitation. Automatic speech-based subtitle alignment remains future work.

## 8. General Lessons

- Test individual modules before integrating them.
- Keep API credentials outside source code.
- Validate input data before generation.
- Record failures and their resolutions.
- Verify final audio and video synchronization before publication.