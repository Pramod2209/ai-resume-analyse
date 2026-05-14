from io import BytesIO

import docx


def parse_docx(content: bytes) -> str:
    document = docx.Document(BytesIO(content))
    paragraphs = [paragraph.text for paragraph in document.paragraphs]
    return "\n".join(paragraphs)
