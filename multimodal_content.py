import os
from dotenv import load_dotenv
from google import genai


load_dotenv()

api_key = os.getenv("API_KEY")

client = genai.Client(api_key=api_key)


response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=[
        {
            "role": "user",
            "parts": [
                {"text": "Que dice el texto de la imagen, en español."},
                {"inline_data": {
                    "mime_type": "image/png",  
                    "data": open("conciencia.png", "rb").read()
                }}
            ]
        }
    ]
)

print(response.text)
