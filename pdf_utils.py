"""
PDF handling for RoastMyResume.ai.
"""
import io
from typing import Optional, Tuple

import PyPDF2

from config import MAX_PDF_SIZE_MB


def extract_text_from_pdf(pdf_bytes: Optional[bytes]) -> Tuple[str, Optional[str]]:
    """
    Extract text from a PDF given as raw bytes (as produced by
    gr.File(type="binary")).

    Returns:
        (extracted_text, warning_message_or_none)
    """
    if pdf_bytes is None:
        return "", None

    size_mb = len(pdf_bytes) / (1024 * 1024)
    if size_mb > MAX_PDF_SIZE_MB:
        return "", f"❌ That PDF is {size_mb:.1f}MB — please upload something under {MAX_PDF_SIZE_MB:.0f}MB."

    try:
        reader = PyPDF2.PdfReader(io.BytesIO(pdf_bytes))
        text = ""
        for page in reader.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"

        if not text.strip():
            return "", "⚠️ Couldn't find any text in that PDF — it might be a scanned image. Try pasting the text instead."

        return text, None
    except Exception as e:
        return "", f"❌ Couldn't read that PDF ({e.__class__.__name__}). Try pasting the text instead."
