import os
from google import genai
from google.genai import types
from pydantic_core.core_schema import model_fields_schema


DEFAULT_MODEL = "gemini-2.0-flash"


def get_client() -> genai.Client:
    API_KEY = os.environ.get("GEMINI_API_KEY")
    if not API_KEY:
        raise Exception("GEMINI_API_KEY is not set")
    return genai.Client(api_key=API_KEY)


def generate_text(prompt: str, model: str = DEFAULT_MODEL) -> str:
    client = get_client()
    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )

    return response.text or ""
