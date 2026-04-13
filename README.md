#   Zero Resume Parser

A lightweight, dependency-friendly Python package to parse resumes into structured JSON for AI, data processing, and automation workflows.

---

##   Overview

**Zero Resume Parser** is built from scratch to extract meaningful information from resumes without relying on heavy or outdated libraries.

It is designed for:

*   AI/ML pipelines
*   Data extraction & analysis
*   Resume screening systems
*   Automation tools

---

##   Features

*   Extract email addresses
*   Extract phone numbers
*   Extract LinkedIn & GitHub profiles
*   Extract technical skills
*   Extract projects
*   Extract experience
*   Output clean structured JSON

---

##   Installation

```bash
pip install zero-resume-parser
```

---

##   Usage

### CLI

```bash
resume-parser resume.pdf
```

### Example Output

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+91XXXXXXXXXX",
  "skills": ["Python", "Machine Learning"],
  "projects": ["AI Chatbot", "Resume Analyzer"],
  "experience": ["Software Engineer at XYZ"]
}
```

---

##   How It Works

1. Extracts raw text from resume (PDF/DOCX)
2. Applies regex + rule-based parsing
3. Identifies key sections (skills, experience, etc.)
4. Outputs structured JSON

---

##   Why Zero Resume Parser?

Unlike traditional parsers:

❌ No heavy dependencies (spaCy conflicts, outdated libs)
❌ No complex setup

✅ Lightweight & fast
✅ Easy to integrate
✅ Fully customizable
✅ Developer-friendly

---

##   Use Cases

* AI Resume Matching Systems
* Job Recommendation Engines
* Applicant Tracking Systems (ATS)
* Data preprocessing for ML models
* Resume analytics dashboards

---

##   Project Structure

```bash
zero_resume_parser/
├── parser/
├── utils/
├── cli.py
└── main.py
```

---

## 🔧 Future Improvements

*   NLP-based skill extraction
*   Semantic matching using embeddings
*   Confidence scoring
*   Multi-language support
*   Better formatting preservation

---

##   Contributing

Contributions are welcome!

Feel free to:

* Open issues
* Submit pull requests
* Suggest features

 

##   Author

Built by **Sudhanva J Rao**
 
