import pdfplumber
from docx import Document

from zero_resume_parser.utils.text_cleaner import clean_text
from zero_resume_parser.extractors.email import extract_email
from zero_resume_parser.extractors.phone import extract_phone
from zero_resume_parser.extractors.links import extract_links
from zero_resume_parser.extractors.skills import extract_skills
from zero_resume_parser.extractors.projects import extract_projects
from zero_resume_parser.extractors.experience import extract_experience

def extract_text(file_path: str) -> str:
    text = ""

    if file_path.endswith('.pdf'):
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + ""

    elif file_path.endswith('.docx'):
        doc = Document(file_path)
        for para in doc.paragraphs:
            text += para.text +"\n"

    return clean_text(text)

def parse_resume(file_path : str) -> str:
    text = extract_text(file_path)

    return {
    "email": extract_email(text),
    "phone": extract_phone(text),
    "links": extract_links(text),
    "skills": extract_skills(text),
    "projects": extract_projects(text),
    "experience": extract_experience(text),
    "raw_text": text[:500]
}