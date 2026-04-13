import re

def extract_experience(text: str):
    """
    Improved experience extraction
    """

    experiences = []

    # Step 1: Extract experience section
    match = re.search(
        r"(experience|professional experience)(.*?)(projects|skills|education|$)",
        text,
        re.IGNORECASE | re.DOTALL
    )

    if not match:
        return experiences

    section = match.group(2).strip()

    # Step 2: Clean bullets
    section = section.replace("∙", " ")

    # Step 3: Extract role + duration (first line)
    first_line_match = re.match(r"([A-Za-z &]+)\s+([A-Za-z]+\s+\d{4})", section)

    role = None
    duration = None

    if first_line_match:
        role = first_line_match.group(1).strip()
        duration = first_line_match.group(2).strip()

    # Step 4: Extract descriptions (bullet points)
    descriptions = re.findall(r"(Conducting.*?|Designing.*?|Implementing.*?)\.", section)

    description_text = " ".join(descriptions)

    # Step 5: Build result
    if role:
        experiences.append({
            "role": role,
            "duration": duration,
            "description": description_text[:300]
        })

    return experiences