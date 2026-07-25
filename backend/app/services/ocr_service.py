import os
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class OCRService:
    """Multi-tiered OCR service using PyMuPDF, pdfplumber, or pytesseract fallback."""

    def extract_text_from_file(self, file_bytes: bytes, filename: str) -> str:
        ext = os.path.splitext(filename)[1].lower()
        if ext in [".pdf"]:
            text = self._extract_pdf_pymupdf(file_bytes)
            if not text or len(text.strip()) < 20:
                text = self._extract_pdf_pdfplumber(file_bytes)
            return text if text else "Unreadable PDF content"
        elif ext in [".png", ".jpg", ".jpeg", ".tiff", ".bmp"]:
            return self._extract_image_tesseract(file_bytes)
        elif ext in [".txt", ".eml", ".msg"]:
            try:
                return file_bytes.decode("utf-8", errors="ignore")
            except Exception:
                return str(file_bytes)
        return "Unsupported file format for OCR text extraction"

    def _extract_pdf_pymupdf(self, file_bytes: bytes) -> str:
        try:
            import fitz  # PyMuPDF
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            extracted = []
            for page in doc:
                extracted.append(page.get_text())
            return "\n".join(extracted)
        except Exception as e:
            logger.warning(f"PyMuPDF extraction failed: {e}")
            return ""

    def _extract_pdf_pdfplumber(self, file_bytes: bytes) -> str:
        try:
            import pdfplumber
            import io
            with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
                extracted = [page.extract_text() or "" for page in pdf.pages]
            return "\n".join(extracted)
        except Exception as e:
            logger.warning(f"pdfplumber extraction failed: {e}")
            return ""

    def _extract_image_tesseract(self, file_bytes: bytes) -> str:
        try:
            import pytesseract
            from PIL import Image
            import io
            image = Image.open(io.BytesIO(file_bytes))
            return pytesseract.image_to_string(image)
        except Exception as e:
            logger.warning(f"Tesseract OCR failed: {e}. Falling back to default text description.")
            return "Image attachment received for complaint analysis."

ocr_service = OCRService()
