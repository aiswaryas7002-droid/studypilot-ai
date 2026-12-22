
import os
import pymupdf
import pytesseract
from PIL import Image
import io

# Windows configuration only
if os.name == "nt":
    pytesseract.pytesseract.tesseract_cmd = (
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )


def extract_text(pdf_file):

    pdf_bytes = pdf_file.getvalue()

    document = pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    extracted_text = ""

    for page_number, page in enumerate(document, start=1):

        print(f"Processing page {page_number}...")

        page_text = page.get_text("text").strip()

        if len(page_text) < 80:

            pix = page.get_pixmap(
                matrix=pymupdf.Matrix(2, 2),
                alpha=False
            )

            image = Image.open(
                io.BytesIO(pix.tobytes("png"))
            )

            page_text = pytesseract.image_to_string(
                image,
                lang="eng"
            )

        extracted_text += (
            f"\n\n--- PAGE {page_number} ---\n\n"
            + page_text
        )

    document.close()

    return extracted_text
