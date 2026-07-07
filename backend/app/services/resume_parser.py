import io

import docx
import fitz  # PyMuPDF import name

def extract_text_from_pdf(file_bytes: bytes) -> str:
    text = ""
    pdf = fitz.open(stream=file_bytes, filetype="pdf")
    for page in pdf:
        text += page.get_text()
    pdf.close()
    return text


def extract_text_from_docx(file_bytes: bytes) -> str:
    document = docx.Document(io.BytesIO(file_bytes))
    return "\n".join(paragraph.text for paragraph in document.paragraphs)


def extract_resume_text(filename: str, file_bytes: bytes) -> str:
    if filename.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_bytes)
    if filename.lower().endswith(".docx"):
        return extract_text_from_docx(file_bytes)
    raise ValueError("Unsupported file type. Please upload PDF or DOCX.")


__all__ = ["extract_resume_text"]


def rewrite_bullet(bullet_text: str) -> str:
    from .llm_client import generate_text

    prompt = f"""You are a professional resume writer. Rewrite the following resume bullet point to be more impactful, using strong action verbs and quantifiable results where reasonable. Keep it to one sentence. Do not add fake numbers — only enhance phrasing and clarity.

Original bullet: "{bullet_text}"

Rewritten bullet:"""
    return generate_text(prompt)
