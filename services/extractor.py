# services/extractor.py
from PIL import Image
from google.genai import types
from prompts.extraction_prompt import EXTRACTION_SYSTEM_PROMPT, ExtractedClaim
from services.gemini_client import generate_with_retry


def extract_claim_and_keywords(user_text: str = "", image_path: str | None = None) -> ExtractedClaim:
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
            response = generate_with_retry(contents=[img, prompt_input], config=config)
    else:
        response = generate_with_retry(contents=[prompt_input], config=config)

    return ExtractedClaim.model_validate_json(response.text)