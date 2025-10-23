import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content_stream(
    model="gemini-2.5-flash",
    contents="¿Puedes contarme un chiste sobre tecnología?"   
)

for chunk in response:
    if chunk.text:
        print(chunk.text, end="", flush=True)