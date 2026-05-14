import PyPDF2
import docx
import re
import spacy

nlp = spacy.load("en_core_web_sm")

skills_db = [
    "python",
    "java",
    "c++",
    "react",
    "flask",
    "aws",
    "machine learning",
    "deep learning",
    "sql",
    "data science"
]

education_keywords = [
    "btech",
    "bachelor",
    "master",
    "mca",
    "bsc",
    "msc",
    "engineering"
]

def extract_text(file_path):

    text = ""

    if file_path.endswith(".pdf"):
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                text += page.extract_text()

    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)

        for para in doc.paragraphs:
            text += para.text

    return text.lower()

def extract_name(text):

    doc = nlp(text)

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text

    return "Name not found"

def extract_skills(text):

    detected_skills = []

    for skill in skills_db:
        if skill in text:
            detected_skills.append(skill)

    return detected_skills

def extract_education(text):

    education = []

    for keyword in education_keywords:
        if keyword in text:
            education.append(keyword)

    return list(set(education))

def extract_experience(text):

    experience_patterns = [
        r'(\d+)\s+years',
        r'(\d+)\s+months'
    ]

    experience = []

    for pattern in experience_patterns:
        matches = re.findall(pattern, text)

        experience.extend(matches)

    return experience

def extract_resume_data(file_path):

    text = extract_text(file_path)

    data = {
        "name": extract_name(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text)
    }

    return data
