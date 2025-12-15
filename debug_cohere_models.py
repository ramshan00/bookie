
import cohere
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("COHERE_API_KEY")
client = cohere.Client(api_key)

# Version check removed

# Try to find list method
if hasattr(client, 'models') and hasattr(client.models, 'list'):
    try:
        print("Fetching models via client.models.list()...")
        response = client.models.list()
        for m in response.models:
            print(f"Found model: {m.name}")
    except Exception as e:
        print(f"client.models.list() failed: {e}")
elif hasattr(client, 'list_models'):
    try:
        print("Fetching models via client.list_models()...")
        response = client.list_models()
        for m in response.models:
            print(f"Found model: {m.name}")
    except Exception as e:
        print(f"client.list_models() failed: {e}")
else:
    print("Could not find list_models method on client.")
    print("Client attributes:", dir(client))

# Test Candidates
candidates = [
    "command-r-08-2024",
    "command-r-plus-08-2024",
    "command-r7b-12-2024",
    "command-light",
    "command-nightly",
    "command-r"
]

print("\nTesting Candidates:")
for model in candidates:
    try:
        client.chat(model=model, message="test", max_tokens=1)
        print(f"✅ Model '{model}' works!")
    except Exception as e:
        print(f"❌ Model '{model}' failed: {e}")
