import json
import pdfplumber
import pytesseract
from PIL import Image
import io

def extract_text(uploaded_file):
    file_type = uploaded_file.type

    # JSON Resume
    if file_type == "application/json":
        data = json.load(uploaded_file)
        text = " ".join(
            data.get("skills", []) +
            data.get("projects", []) +
            data.get("experience", [])
        )
        return text.lower(), data.get("skills", [])

    # PDF Resume
    elif file_type == "application/pdf":
        text = ""
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text.lower(), extract_skills_from_text(text)

    # Image Resume
    elif file_type in ["image/png", "image/jpeg"]:
        image = Image.open(uploaded_file)
        text = pytesseract.image_to_string(image)
        return text.lower(), extract_skills_from_text(text)

    else:
        raise ValueError("Unsupported file format")
