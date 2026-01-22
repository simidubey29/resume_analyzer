import json
import pdfplumber
from PIL import Image
import pytesseract
import io

def parse_resume(uploaded_file):
    file_type = uploaded_file.type

    # JSON
    if file_type == "application/json":
        return json.load(uploaded_file)

    # PDF
    elif file_type == "application/pdf":
        text = ""
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return {"raw_text": text}

    # Images
    elif file_type in ["image/png", "image/jpeg", "image/jpg"]:
        image = Image.open(io.BytesIO(uploaded_file.read()))
        text = pytesseract.image_to_string(image)
        return {"raw_text": text}

    else:
        raise ValueError("Unsupported file format")
