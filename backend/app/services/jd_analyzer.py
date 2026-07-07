SKILL_KEYWORDS = [
    "python", "java", "c++", "javascript", "typescript", "react", "node.js",
    "fastapi", "django", "flask", "sql", "mysql", "postgresql", "mongodb",
    "docker", "kubernetes", "aws", "gcp", "azure", "git", "github",
    "tensorflow", "pytorch", "scikit-learn", "opencv", "nlp",
    "machine learning", "deep learning", "data science", "pandas", "numpy",
    "rest api", "graphql", "html", "css", "tailwind", "linux",
    "ci/cd", "agile", "rag", "llm", "langchain", "langgraph",
]


def extract_skills(text: str) -> list[str]:
    text_lower = text.lower()
    return [skill for skill in SKILL_KEYWORDS if skill in text_lower]


__all__ = ["extract_skills"]