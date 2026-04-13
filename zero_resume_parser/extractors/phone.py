import re

def extract_phone(text: str) -> str:
    match = re.search(r"\+?\d[\d\s-]{8,15}\d", text)
    return match.group(0) if match else None