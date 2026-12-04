import os

from dotenv import load_dotenv

load_dotenv()

# Set EURI_API_KEY in a local .env file (see .env.example) — never commit real keys.
EURI_API_KEY = os.getenv("EURI_API_KEY")
