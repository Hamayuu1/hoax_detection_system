import os
import sys
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from services.extractor import extract_claim_and_keywords
from services.search_engine import search_trusted_media
from services.verifier import verify_claim

def run_sample_test():
    sample_text = (
        "Beredar kabar bahwa pemerintah resmi menghapus seluruh tarif tol di Pulau Jawa "
        "mulai bulan depan untuk menekan biaya logistik."
    )

    print("1. Mengekstrak klaim dan kata kunci...")
    extracted = extract_claim_and_keywords(user_text=sample_text)
    print(json.dumps(extracted.model_dump(), indent=2, ensure_ascii=False))

    print("\n2. Mencari bukti dari media terpercaya...")
    evidence = search_trusted_media(keywords=extracted.search_keywords)
    print(f"Ditemukan {len(evidence)} artikel rujukan.")

    print("\n3. Memverifikasi kebenaran klaim...")
    result = verify_claim(claim_data=extracted, evidence_list=evidence)
    print(json.dumps(result.model_dump(), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    run_sample_test()