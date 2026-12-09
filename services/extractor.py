# services/extractor.py
from PIL import Image
from google import genai
from google.genai import types
from config import Config
from prompts.extraction_prompt import EXTRACTION_SYSTEM_PROMPT, ExtractedClaim

def _get_client() -> genai.Client:
    if not Config.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY belum diatur pada berkas .env.")
    return genai.Client(api_key=Config.GEMINI_API_KEY)

def extract_claim_and_keywords(user_text: str = "", image_path: str | None = None) -> ExtractedClaim:
    client = _get_client()
    prompt_input = (
        f"Teks keterangan pengguna: {user_text}"
        if user_text
        else "Ekstrak seluruh informasi dan teks yang terdapat pada gambar ini."
    )

    config = types.GenerateContentConfig(
        system_instruction=EXTRACTION_SYSTEM_PROMPT,
        response_mime_type="application/json",
        response_schema=ExtractedClaim,
        temperature=0.1,
    )

    if image_path:
        with Image.open(image_path) as img:
            response = client.models.generate_content(
                model=Config.GEMINI_MODEL,
                contents=[img, prompt_input],
                config=config,
            )
    else:
        response = client.models.generate_content(
            model=Config.GEMINI_MODEL,
            contents=[prompt_input],
            config=config,
        )

    return ExtractedClaim.model_validate_json(response.text)