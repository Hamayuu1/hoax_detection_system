# Hoax Detection System

Aplikasi web berbasis Python dan Flask untuk memverifikasi kebenaran berita atau informasi yang beredar dari input berupa teks maupun gambar (seperti tangkapan layar artikel, poster media sosial, atau pesan berantai).

Sistem ini dirancang untuk membantu pengguna memeriksa fakta secara otomatis dengan membandingkan klaim informasi terhadap pemberitaan dari portal media kredibel dan basis data pemeriksa fakta di Indonesia.

---

## Cara kerja system

Setiap informasi yang dimasukkan pengguna diproses melalui tiga tahapan utama:

1. **Ekstraksi Teks & Pemahaman Konteks Visual**
   Jika pengguna mengunggah gambar, sistem menggunakan **Gemini Multimodal** untuk membaca seluruh tulisan yang tertera di dalam gambar (OCR) sekaligus mencatat konteks visualnya agar konten satire atau meme tidak salah diartikan. Teks hasil pembacaan gambar kemudian digabungkan dengan keterangan pengguna dan disaring menjadi inti klaim faktual beserta kata kunci pencarian.
2. **Pencarian Bukti pada Media Terpercaya**
   Kata kunci yang dihasilkan digunakan untuk mencari artikel berita pembanding melalui **Tavily Search API**. Pencarian dibatasi secara ketat hanya pada domain media kredibel dan pemeriksa fakta, meliputi:
   - `kompas.com`
   - `detik.com`
   - `cnnindonesia.com`
   - `antaranews.com`
   - `tempo.co`
   - `turnbackhoax.id` (Mafindo)
3. **Verifikasi Logika & Penarikan Kesimpulan**
   Klaim utama dibandingkan dengan cuplikan artikel berita yang ditemukan untuk menentukan salah satu dari empat status berikut:
   - **VALID**: Klaim didukung penuh oleh pemberitaan media terpercaya.
   - **HOAX**: Klaim dibantah oleh bukti fakta dari sumber kredibel.
   - **MENYESATKAN**: Informasi memuat fakta yang dipelintir konteksnya atau berupa satire.
   - **BELUM TERVERIFIKASI**: Tidak ditemukan artikel relevan pada media rujukan untuk membenarkan maupun membantah klaim.

---

## Teknologi yang Digunakan

- **Backend**: Python, Flask
- **AI & Pemrosesan Multimodal**: Google Gemini API (`google-genai`)
- **Pencarian Referensi Berita**: Tavily Python SDK (`tavily-python`)
- **Validasi Struktur Data**: Pydantic

---

## Cara Menjalankan

1. Buat dan aktifkan lingkungan virtual Python.

   ```powershell
   python -m venv venv
   # Windows PowerShell
   .\venv\Scripts\Activate.ps1
   # Linux atau macOS
   source venv/bin/activate
   ```

2. Pasang seluruh pustaka yang dibutuhkan.

   ```bash
   pip install -r requirements.txt
   ```

3. Salin `.env.example` menjadi `.env`, lalu isi kunci API yang diperlukan.

   ```env
   GEMINI_API_KEY=api_key_google_gemnini
   TAVILY_API_KEY=api_key_tavily_
   FLASK_SECRET_KEY=string_acak_rahasia
   ```

4. Jalankan server aplikasi web.

   ```bash
   python app.py
   ```

   Buka peramban dan akses alamat `http://127.0.0.1:5000` untuk mulai menguji input teks maupun gambar.

5. Jalankan skrip pengujian backend secara terpisah apabila ingin memeriksa alur pemrosesan tanpa antarmuka web.

   ```bash
   python tests/test_pipeline.py
   ```