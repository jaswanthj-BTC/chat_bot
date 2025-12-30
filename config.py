import os
from dotenv import load_dotenv
import logging


load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")
if not GROQ_MODEL:
    raise ValueError("GROQ_MODEL not found in .env file")

logging.info(f"Config loaded: Model={GROQ_MODEL}")