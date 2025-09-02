import base64
import os

import requests

os.makedirs("tmp", exist_ok=True)

url = "https://openrouter.ai/api/v1/chat/completions"
model = "google/gemini-2.5-flash-image-preview:free"

headers = {
    "Authorization": f"Bearer {os.environ.get('OPENROUTER_API_KEY')}",
    "Content-Type": "application/json"
}
payload = {
    "model": model,
    "messages": [
        {
            "role": "user",
            "content": "gen a beautiful sunset over mountains"
        }
    ],
    "modalities": ["image", "text"],
}

response = requests.post(url, headers=headers, json=payload)
result = response.json()

if result.get("choices"):
    message = result["choices"][0]["message"]
    if message.get("images"):
        for image in message["images"]:
            image_url: str = image["image_url"]["url"]
            filename = f"tmp/{result["id"]}.png"
            with open(filename, "wb") as f:
                f.write(base64.b64decode(image_url.removeprefix("data:image/png;base64,")))
            print(f"{image_url[:50]}")
