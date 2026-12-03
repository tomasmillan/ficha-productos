# Ficha de productos con IA

Herramienta web que genera la ficha completa de un producto para una tienda online a partir de una sola foto. Subís la imagen y la IA la analiza y escribe el título, la descripción, los beneficios y un copy para Instagram, listos para copiar en Tiendanube o Shopify.

## Sobre el proyecto

Es el tercer proyecto del curso de Python e IA que estoy haciendo. Cargar productos en una tienda lleva tiempo: pensar el título, escribir la descripción, los beneficios y el copy del anuncio. Lo pensé para mi tienda de dropshipping y para clientes con catálogos grandes, como tiendas de asadores y kamados, que necesitan cargar muchas fichas rápido.

Lo nuevo que aprendí en este proyecto: mandarle imágenes a la IA para que las analice (visión) y recibir archivos desde una página web.

## Cómo funciona

1. Elegís la foto del producto en la página.
2. JavaScript la envía a la API como archivo (`FormData`).
3. La API en Python (FastAPI) valida el formato y el tamaño, la convierte a base64 y se la manda a Claude.
4. Claude analiza la imagen y devuelve la ficha.
5. La página muestra la ficha y la guarda en un historial con miniatura.

## Tecnologías

- **Backend:** Python, FastAPI, Claude API (Anthropic) con visión
- **Frontend:** HTML, CSS, JavaScript
- **Deploy:** Render

## Correrlo en local

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "ANTHROPIC_API_KEY=tu_api_key" > .env
uvicorn api:app --reload
```

Después abrí http://127.0.0.1:8000

## API

`POST /generate_sheet`: recibe un archivo de imagen en el campo `image` (JPEG, PNG, GIF o WEBP, hasta 5 MB).

Respuesta:

```json
{ "product_sheet": "Título\nDescripción\nBeneficio 1\nBeneficio 2\nCopy" }
```

## Autor

**Tomás Millán**: publicista y desarrollador frontend, fundador de [TML Studio](https://tmlstudio.online).

[LinkedIn](https://www.linkedin.com/in/tomasmillanlanhozo/) · [GitHub](https://github.com/tomasmillan)