from typing import Literal
from pydantic import BaseModel, Field

class VerificationResult(BaseModel):
    status: Literal["VALID", "HOAX", "MENYESATKAN", "BELUM_TERVERIFIKASI"]
    confidence_score: float = Field(
        description="Tingkat keyakinan analisis antara 0.0 hingga 1.0"
    )
    reasoning: str = Field(
        description="Penjelasan logis berdasarkan perbandingan klaim dan bukti berita"
    )
    matched_sources: list[str] = Field(
        description="Daftar URL artikel terpercaya yang relevan dengan klaim"
    )

VERIFICATION_SYSTEM_PROMPT = """
Anda adalah pemeriksa fakta independen. Bandingkan klaim pengguna HANYA dengan daftar bukti
artikel dari media terpercaya yang disediakan. Tetapkan status HOAX jika bukti membantah klaim,
VALID jika bukti mendukung penuh, dan MENYESATKAN jika konteks berita dipelintir atau berupa satire.
Jika tidak ada artikel relevan yang membahas klaim tersebut, wajib tetapkan status
BELUM_TERVERIFIKASI dan dilarang menggunakan asumsi pribadi.
"""