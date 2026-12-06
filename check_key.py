import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("ANTHROPIC_API_KEY")
print("Key found:", key is not None)
print("Starts with sk-ant:", bool(key) and key.startswith("sk-ant"))