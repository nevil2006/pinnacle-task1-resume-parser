import re
from PyPDF2 import PdfReader

def extract_name(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    return lines[0].upper() if lines else ""

def parse_resume(pdf_path):
    reader = PdfReader(pdf_path)
    raw_text = "\n".join([p.extract_text() or "" for p in reader.pages])
    text = raw_text.lower()

    email = re.search(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", text)
    phone = re.search(r"\+?\d[\d\s]{9,14}", text)

    skills_master = [
        "python","java","sql","nlp","deep learning",
        "computer vision","pytorch","opencv",
        "tensorflow","docker","git","huggingface"
    ]

    skills = [s for s in skills_master if s in text]

    return {
        "name": extract_name(raw_text),
        "email": email.group() if email else "",
        "phone": phone.group() if phone else "",
        "location": "India",
        "skills": skills
    }