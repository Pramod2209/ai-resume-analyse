import re


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


def split_skills(raw: str) -> list[str]:
    if not raw:
        return []

    parts = re.split(r"[,;\n]", raw)
    return [part.strip().lower() for part in parts if part.strip()]
