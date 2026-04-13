def extract_skills(text: str):
    """
    Extract and normalize skills from resume text
    """

    # predefined skill set (expand later)
    SKILLS_DB = {
        "python": ["python", "py"],
        "java": ["java"],
        "javascript": ["javascript", "js"],
        "react": ["react", "react.js"],
        "fastapi": ["fastapi"],
        "sql": ["sql"],
        "postgresql": ["postgresql", "postgres"],
        "docker": ["docker"],
        "machine learning": ["machine learning", "ml"],
        "deep learning": ["deep learning", "dl"],
        "opencv": ["opencv"],
        "pytorch": ["pytorch"],
    }

    text_lower = text.lower()

    found_skills = set()

    for skill, variations in SKILLS_DB.items():
        for v in variations:
            if v in text_lower:
                found_skills.add(skill)

    return sorted(list(found_skills))