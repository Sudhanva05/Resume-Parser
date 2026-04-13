import re

def extract_projects(text: str):
    """
    Improved project extraction
    """

    projects = []

    # Step 1: Find project section
    match = re.search(
        r"(projects|academic projects)(.*?)(skills|experience|education|$)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not match:
        return projects

    section = match.group(2)

    # Step 2: Split by numbered projects (1. 2. 3.)
    items = re.split(r"\b\d+\.\s", section)

    for item in items:
        item = item.strip()

        if len(item) < 40:
            continue

        # Step 3: Extract title (first line or first sentence)
        title_match = re.match(r"([A-Z][A-Za-z0-9 ,\-]+)", item)

        title = title_match.group(0) if title_match else item[:60]

        projects.append({
            "title": title.strip(),
            "description": item[:200].strip()   
            
        })

    return projects