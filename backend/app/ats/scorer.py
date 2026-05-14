from app.utils.text import normalize_text


def score_skills(resume_text: str, required_skills: list[str]) -> dict:
    normalized_text = normalize_text(resume_text)
    required = [skill.strip().lower() for skill in required_skills if skill.strip()]

    if not required:
        return {
            "matched_skills": [],
            "missing_skills": [],
            "ats_score": 0,
            "suggestions": ["Provide at least one required skill to score the resume."],
        }

    matched = [skill for skill in required if skill in normalized_text]
    missing = [skill for skill in required if skill not in normalized_text]

    ats_score = round((len(matched) / len(required)) * 100, 2)
    suggestions = [f"Consider adding evidence of {skill}." for skill in missing]

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "ats_score": ats_score,
        "suggestions": suggestions,
    }
