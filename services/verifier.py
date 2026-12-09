# services/verifier.py
import json
from google import genai
from google.genai import types
from config import Config
from prompts.extraction_prompt import ExtractedClaim
from prompts.verification_prompt import VERIFICATION_SYSTEM_PROMPT, VerificationResult

def _get_client() -> genai.Client:
    if not Config.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY belum diatur pada berkas .env.")
    return genai.Client(api_key=Config.GEMINI_API_KEY)

def verify_claim(claim_data: ExtractedClaim, evidence_list: list[dict]) -> VerificationResult:
    client = _get_client()
    payload = {
        "klaim_utama": claim_data.normalized_claim,
        "teks_pada_gambar": claim_data.extracted_text,
        "konteks_visual": claim_data.visual_context,
        "bukti_media_terpercaya": evidence_list,
    }

    response = client.models.generate_content(
        model=Config.GEMINI_MODEL,
        contents=json.dumps(payload, ensure_ascii=False),
        config=types.GenerateContentConfig(
            system_instruction=VERIFICATION_SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=VerificationResult,
            temperature=0.0,
        ),
    )

    return VerificationResult.model_validate_json(response.text)