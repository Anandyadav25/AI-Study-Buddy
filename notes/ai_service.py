from google import genai
from dotenv import load_dotenv
from pathlib import Path
import os

# Load .env from the project root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Read API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def generate_summary(text):
    prompt = f"""
You are an AI Study Buddy.

Summarize the following study notes in simple, easy-to-understand language.

Notes:
{text}
"""

    response = client.models.generate_content(
    model="gemini-flash-latest",
    contents=prompt,
)

    return response.text