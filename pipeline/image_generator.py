
import os
import json
import base64
import urllib.request
import urllib.error
from pathlib import Path
from dotenv import load_dotenv


MODEL = "@cf/black-forest-labs/flux-1-schnell"


def generate_image(prompt, output_path):
    # Load credentials
    project_folder = Path(__file__).resolve().parent.parent
    load_dotenv(project_folder / ".env")

    account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
    api_token = os.getenv("CLOUDFLARE_API_TOKEN")

    if not account_id or not api_token:
        raise ValueError("Cloudflare credentials are missing.")

    # Prepare API request
    url = (
        f"https://api.cloudflare.com/client/v4/accounts/"
        f"{account_id}/ai/run/{MODEL}"
    )

    payload = {
    "prompt": prompt,
    "steps": 8
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    # Send request to Cloudflare
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        if not result.get("success"):
            raise RuntimeError(f"Cloudflare API error: {result.get('errors')}")

        # Decode generated image
        image_data = base64.b64decode(result["result"]["image"])

        # Save image
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(image_data)

        print(f"SUCCESS: Image saved to {output_path}")

        return output_path

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"Cloudflare HTTP error {error.code}: {details}"
        ) from error
