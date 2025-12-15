import os
import sys
from dotenv import load_dotenv
import psycopg2
from qdrant_client import QdrantClient

import time

# Force unbuffered output
sys.stdout.reconfigure(line_buffering=True)

print("Script started...", flush=True)

if os.path.exists('.env'):
    print("Loading from .env", flush=True)
    load_dotenv('.env')
elif os.path.exists('.env.example'):
    print("Loading from .env.example", flush=True)
    load_dotenv('.env.example')
else:
    print("No .env or .env.example found", flush=True)

def check_neon():
    print("\n--- Checking Neon Database ---", flush=True)
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        print("DATABASE_URL not found", flush=True)
        return False
    
    try:
        print(f"Connecting to Neon...", flush=True)
        # Set connect_timeout to 5 seconds
        conn = psycopg2.connect(db_url, connect_timeout=5)
        cur = conn.cursor()
        cur.execute("SELECT 1;")
        print("✅ Neon Database connection successful!", flush=True)
        cur.close()
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Neon Database connection failed: {e}", flush=True)
        return False

def check_qdrant():
    print("\n--- Checking Qdrant ---", flush=True)
    qdrant_url = os.getenv("QDRANT_URL")
    qdrant_key = os.getenv("QDRANT_API_KEY")
    
    if not qdrant_url or not qdrant_key:
        print("QDRANT_URL or QDRANT_API_KEY not found", flush=True)
        return False
        
    try:
        print(f"Connecting to Qdrant at {qdrant_url}...", flush=True)
        client = QdrantClient(url=qdrant_url, api_key=qdrant_key, timeout=5)
        collections = client.get_collections()
        print("✅ Qdrant connection successful!", flush=True)
        print(f"   Collections found: {[c.name for c in collections.collections]}", flush=True)
        return True
    except Exception as e:
        print(f"❌ Qdrant connection failed: {e}", flush=True)
        return False

import cohere
import time

# ... (previous imports and functions)

def check_cohere():
    print("\n--- Checking Cohere ---", flush=True)
    api_key = os.getenv("COHERE_API_KEY")
    if not api_key:
        print("COHERE_API_KEY not found", flush=True)
        return False
        
    try:
        print("Connecting to Cohere...", flush=True)
        client = cohere.Client(api_key)
        response = client.chat(
            model=os.getenv("COHERE_MODEL", "command-r-plus"),
            message="Hello",
            temperature=0.7
        )
        print("✅ Cohere connection successful!", flush=True)
        return True
    except Exception as e:
        print(f"❌ Cohere connection failed: {e}", flush=True)
        return False

if __name__ == "__main__":
    print("Starting verification checks main...", flush=True)
    
    neon_ok = check_neon()
    qdrant_ok = check_qdrant()
    # openai_ok = check_openai() # Replaced
    cohere_ok = check_cohere()
    
    print("\n============== SUMMARY ==============", flush=True)
    print(f"Neon:   {'✅ OK' if neon_ok else '❌ FAILED'}", flush=True)
    print(f"Qdrant: {'✅ OK' if qdrant_ok else '❌ FAILED'}", flush=True)
    print(f"Cohere: {'✅ OK' if cohere_ok else '❌ FAILED'}", flush=True)
