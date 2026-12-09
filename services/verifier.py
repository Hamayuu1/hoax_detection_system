# services/verifier.py
import json
from google.genai import types
from prompts.extraction_prompt import ExtractedClaim
from prompts.verification_prompt import VERIFICATION_SYSTEM_PROMPT, VerificationResult
from services.gemini_client import generate_with_retry


def verify_claim(claim_data: ExtractedClaim, evidence_list: list[dict]) -> VerificationResult:
    payload = {
        "klaim_utama": claim_data.normalized_claim,
        "teks_pada_gambar": claim_data.extracted_text,
        "konteks_visual": claim_data.visual_context,
        "bukti_media_terpercaya": evidence_list,
    }

    config = types.GenerateContentConfig(
        system_instruction=VERIFICATION_SYSTEM_PROMPT,
        response_mime_type="application/json",
        response_schema=VerificationResult,
        temperature=0.0,
    )

    response = generate_with_retry(
        contents=json.dumps(payload, ensure_ascii=False),
        config=config,
    )

    return VerificationResult.model_validate_json(response.text)