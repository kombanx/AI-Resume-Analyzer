import re


def clean_text(text):
    """Normalize and clean extracted text for analysis."""
    if not text:
        return ''

    text = text.replace('\n', ' ')
    text = re.sub(r'\s+', ' ', text)
    return text.strip()
