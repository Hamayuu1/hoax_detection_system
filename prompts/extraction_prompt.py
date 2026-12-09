from pydantic import BaseModel, Field

class ExtractedClaim(BaseModel):
    extracted_text: str = Field(
        description="Seluruh teks yang terbaca dari gambar jika tersedia"
    )
    visual_context: str = Field(
        description="Deskripsi singkat konteks gambar untuk mendeteksi meme atau satire"
    )
    normalized_claim: str = Field(
        description="Inti klaim faktual utama dalam satu kalimat netral"
    )
    search_keywords: list[str] = Field(
        description="Dua sampai tiga kueri pencarian singkat untuk mencari berita pembanding"
    )

EXTRACTION_SYSTEM_PROMPT = """
Anda adalah analis ekstraksi informasi. Tugas Anda membaca teks dari gambar jika diberikan
dan menggabungkannya dengan teks input pengguna. Saring kalimat provokatif lalu ambil inti
klaim faktual yang mencakup subjek, peristiwa, lokasi, dan waktu. Jika gambar berupa meme
atau satire, jelaskan konteks visualnya secara objektif tanpa menambahkan opini.
"""