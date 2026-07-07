import os
import PyPDF2


def extract_text_from_pdf(file_path):
    """Extract text from a PDF file using PyPDF2."""
    if not os.path.exists(file_path):
        raise FileNotFoundError('PDF file not found.')

    reader = PyPDF2.PdfReader(file_path)
    text_parts = []
    for page in reader.pages:
        text = page.extract_text() or ''
        text_parts.append(text)

    return '\n'.join(text_parts)
