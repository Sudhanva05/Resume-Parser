import re

def clean_text(text: str) -> str:
    if not text:
        return ""

    # Replace separators like |
    text = text.replace("|", " ")

    # Add space before capital words (basic fix)
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()