import base64
import anthropic
import mimetypes
import sys
from dotenv import load_dotenv

load_dotenv()

if len(sys.argv) < 2:
    print("Uso: python prueba_foto.py <image_path>")
    sys.exit(1)

image_path = sys.argv[1]
media_type, _ = mimetypes.guess_type(image_path)
allowed_formats = ["image/jpeg", "image/png", "image/gif", "image/webp"]

if media_type not in allowed_formats:
    print("Formato de imagen no permitido. Por favor, use una imagen en formato JPEG, PNG, GIF o WEBP.")
    sys.exit(1)

client = anthropic.Anthropic(timeout=30, max_retries=1)


with open(image_path, "rb") as image_file:
    image_bytes = image_file.read()
    image_data = base64.b64encode(image_bytes).decode("utf-8")

messages = [
    {
        "role": "user",
        "content": [
            {
                "type": "image",
                "source": {
                    "type": "base64",
                    "data": image_data,
                    "media_type": media_type,
                },
            },
            {
                "type": "text",
                "text": "Describe el producto en la imagen."
            }
        ]
    }
]

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1500,
    messages=messages,
    temperature=0.7,
)   

text = "".join(b.text for b in response.content if b.type == "text")
print(text)
