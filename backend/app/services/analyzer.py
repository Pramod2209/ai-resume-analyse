from app.ats.scorer import score_skills
from app.parsers.docx_parser import parse_docx
from app.parsers.pdf_parser import parse_pdf
from app.utils.text import split_skills


def extract_candidate_name(text: str) -> str:
    for line in text.splitlines():
        clean_line = line.strip()
        if clean_line:
            return clean_line[:120]
    return "Unknown"


def analyze_resume(filename: str, content: bytes, required_skills_raw: str) -> dict:
    if filename.lower().endswith(".pdf"):
        resume_text = parse_pdf(content)
    else:
        resume_text = parse_docx(content)

    required_skills = split_skills(required_skills_raw)

    ats_result = score_skills(resume_text, required_skills)

    return {
        "candidate_name": extract_candidate_name(resume_text),
        "required_skills": required_skills,
        "matched_skills": ats_result["matched_skills"],
        "missing_skills": ats_result["missing_skills"],
        "ats_score": ats_result["ats_score"],
        "suggestions": ats_result["suggestions"],
    }
