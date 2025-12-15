
import cohere
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("COHERE_API_KEY")
if not api_key:
    print("No API key found")
    exit(1)

client = cohere.Client(api_key)
try:
    models = client.list_models()
    print("Available Models:")
    for model in models.models:
        print(f"- {model.name}")
except Exception as e:
    print(f"Error listing models: {e}")
