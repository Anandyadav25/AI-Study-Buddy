from google import genai
from dotenv import load_dotenv
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def generate_study_material(text):

    prompt = f"""
You are an AI Study Buddy.

Read the following notes and generate the output in EXACTLY this format.

========================
SUMMARY
========================

(Write a concise summary using bullet points.)

========================
FLASHCARDS
========================

Flashcard 1
Q:
A:

Flashcard 2
Q:
A:

Generate 8 flashcards only.

Notes:

{text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text