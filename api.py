import base64

import anthropic
from dotenv import load_dotenv
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

load_dotenv()
client = anthropic.Anthropic(timeout=30, max_retries=1)

app = FastAPI(title="Ficha de productos")

ALLOWED_FORMATS = ["image/jpeg", "image/png", "image/gif", "image/webp"]
MAX_SIZE = 5 * 1024 * 1024


@app.get("/")
def page():
    return FileResponse("index.html")


@app.get("/style.css")
def styles():
    return FileResponse("style.css")


@app.get("/script.js")
def script():
    return FileResponse("script.js")


@app.post("/generate_sheet")
async def generate_sheet(image: UploadFile = File(...)):
    if image.content_type not in ALLOWED_FORMATS:
        raise HTTPException(status_code=400, detail="Formato no permitido. Usá JPEG, PNG, GIF o WEBP.")

    image_bytes = await image.read()
    if len(image_bytes) > MAX_SIZE:
        raise HTTPException(status_code=400, detail="La imagen pesa más de 5 MB.")

    image_data = base64.b64encode(image_bytes).decode("utf-8")

    prompt = """Sos un experto en e-commerce y marketing visual en Argentina.
Mirá la foto del producto y armá una ficha para una tienda online.
Respondé SOLO con 5 líneas, sin títulos ni texto extra:
- Título del producto
- Descripción en 2 oraciones
- Beneficio principal
- Segundo beneficio
- Un copy corto para un anuncio de Instagram"""

    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": image.content_type,
                        "data": image_data,
                    },
                },
                {"type": "text", "text": prompt},
            ],
        }
    ]

    try:
        response = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=2000,
            messages=messages,
        )
    except anthropic.APIError as e:
        raise HTTPException(status_code=502, detail=f"Error de la API de Claude: {e}")

    text = "".join(b.text for b in response.content if b.type == "text").strip()
    if not text:
        raise HTTPException(status_code=502, detail="La IA no llegó a responder, probá de nuevo")

    return {"product_sheet": text}