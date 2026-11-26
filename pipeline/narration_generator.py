
import os
import time
import base64
from pathlib import Path

from dotenv import load_dotenv
from google import genai


def generate_narration():

    # 1. Load environment variables
    project_folder = Path(__file__).resolve().parent.parent
    load_dotenv(project_folder / ".env")

    # 2. Read and check API key
    api_key = os.getenv("GEMINI_API_KEY")

    print(
        "API key first 3 characters:",
        api_key[:3] if api_key else "NOT FOUND"
    )

    if not api_key or api_key == "test_key_12345":
        raise ValueError("Valid Gemini API key is required.")

    # 3. Connect to Gemini
    client = genai.Client(
        api_key=api_key,
        http_options={"api_version": "v1beta"}
    )

    # 4. Amharic narration
    narration = """
    የሕይወቴ ታሪክ የጀመረው፣ ገና አምስት ወር ሳይሞላኝ ነበር።

    አባቴና እናቴ ተለያዩ። አባቴም ወደ ሱዳን ሄደ።

    ያደግሁት ከአያቴ ጋር ነበር။
    አባቴን ሳላውቅ አደግሁ።

    በትምህርቴ ብዙ ተቸገርኩ።
    የሚደግፈኝና የሚመራኝ ሰው እንደሚያስፈልገኝ ይሰማኝ ነበር።

    ከዓመታት በኋላ፣ በአስራ አንደኛና
    አስራ ሁለተኛ ክፍል ተማሪ ሳለሁ፣
    አባቴ ታሞ ወደ ቤት ተመለሰ።

    ከመሞቱ በፊት ሁለት ወር አብሬው ቆየሁ።
    ከትምህርት በኋላ እንከባከበው ነበር።
    ከልቤም እወደው ነበር።

    አባቴ በሕይወቱ መጨረሻ ላይ ተጸጽቶ ነበር።
    ከዚያም አንድ የማልረሳውን ምክር ሰጠኝ።

    እንቁላል ቀስ በቀስ በእግር ይሄዳል።

    ያኔ የተናገረኝ ቃል ዛሬም ይመራኛል።
    በትዕግሥት፣ በትንንሽ እርምጃዎች
    ወደ ስኬት መድረስ እንደሚቻል አስተማረኝ።

    ወደ ዩኒቨርሲቲ ገባሁ።
    በቀስታ ተማርኩ፣ አደግሁ፣ ሥራ አገኘሁ።
    ዛሬም አዲስ ሕልም አለኝ፤
    የAI መሐንዲስ መሆን።

    የአባቴ ቃል ግን አልተለየኝም።
    እንቁላል ቀስ በቀስ በእግር ይሄዳል።
    """

    # 5. Generate speech
    print("Generating Amharic narration...")
    start_time = time.perf_counter()

    interaction = client.interactions.create(
        model="gemini-3.8-flash-tts",
        input=[{
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": narration,
                "annotations": [{
                    "type": "speech_metadata",
                    "style": (
                        "Warm, emotional, reflective storytelling. "
                        "Speak naturally and slowly with gentle pauses."
                    )
                }]
            }]
        }],
        response_format={"type": "audio"},
        
        generation_config={
            "speech_config": [
                 {"voice": "Charon"}
            ]
        }
    )

    # 6. Save audio
    if not interaction.output_audio or not interaction.output_audio.data:
        raise RuntimeError("Gemini returned no audio.")

    audio_data = base64.b64decode(interaction.output_audio.data)

    output_folder = project_folder / "outputs" / "audio"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "narration_am.wav"
    output_file.write_bytes(audio_data)

    latency = time.perf_counter() - start_time

    print("SUCCESS: Amharic narration generated!")
    print("Saved:", output_file)
    print("Generation time:", round(latency, 2), "seconds")


if __name__ == "__main__":
    generate_narration()
