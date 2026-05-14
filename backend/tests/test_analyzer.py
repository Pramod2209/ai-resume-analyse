from app.ats.scorer import score_skills
from app.utils.text import split_skills


def test_score_skills_matches_required_list():
    resume_text = "Python\nAWS\nFastAPI"
    required = split_skills("python, aws, docker")
    result = score_skills(resume_text, required)

    assert result["ats_score"] == 66.67
    assert "python" in result["matched_skills"]
    assert "docker" in result["missing_skills"]
