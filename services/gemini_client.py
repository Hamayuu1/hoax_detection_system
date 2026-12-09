import time
from google import genai
from google.genai import errors, types
from config import Config


def get_gemini_client() -> genai.Client:
    if not Config.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY belum diatur pada berkas .env.")
    return genai.Client(api_key=Config.GEMINI_API_KEY)


def generate_with_retry(
    contents: list | str,
    config: types.GenerateContentConfig,
    max_retries: int = 3,
    base_delay: float = 2.0,
):
    client = get_gemini_client()
    last_error = None

    for attempt in range(max_retries):
        try:
            return client.models.generate_content(
                model=Config.GEMINI_MODEL,
                contents=contents,
                config=config,
            )
        except errors.APIError as exc:
            last_error = exc
            if getattr(exc, "code", None) in (429, 503) and attempt < max_retries - 1:
                time.sleep(base_delay * (2 ** attempt))
                continue
            raise

    raise last_error