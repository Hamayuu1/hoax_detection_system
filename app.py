import os
import uuid
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from config import Config
from services.extractor import extract_claim_and_keywords
from services.search_engine import search_trusted_media
from services.verifier import verify_claim

app = Flask(__name__)
app.config.from_object(Config)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)


def is_allowed_file(filename: str) -> bool:
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS
    )


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    user_text = request.form.get("text", "").strip()
    image_file = request.files.get("image")
    saved_image_path = None

    has_image = image_file is not None and image_file.filename != ""

    if not user_text and not has_image:
        return jsonify({
            "error": "Masukkan teks berita atau unggah gambar terlebih dahulu."
        }), 400

    try:
        if has_image:
            if not is_allowed_file(image_file.filename):
                return jsonify({
                    "error": "Format gambar tidak didukung. Gunakan PNG, JPG, JPEG, atau WEBP."
                }), 400

            ext = secure_filename(image_file.filename).rsplit(".", 1)[1].lower()
            unique_name = f"{uuid.uuid4().hex}.{ext}"
            saved_image_path = os.path.join(app.config["UPLOAD_FOLDER"], unique_name)
            image_file.save(saved_image_path)

        extracted = extract_claim_and_keywords(
            user_text=user_text,
            image_path=saved_image_path,
        )
        evidence = search_trusted_media(keywords=extracted.search_keywords)
        verification = verify_claim(claim_data=extracted, evidence_list=evidence)

        return jsonify({
            "extracted_claim": extracted.model_dump(),
            "evidence": evidence,
            "verification": verification.model_dump(),
        })

    except Exception as exc:
        return jsonify({
            "error": f"Terjadi kesalahan saat memproses permintaan: {str(exc)}"
        }), 500

    finally:
        if saved_image_path and os.path.exists(saved_image_path):
            os.remove(saved_image_path)


if __name__ == "__main__":
    app.run(debug=True)