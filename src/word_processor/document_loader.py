from docx import Document
from pathlib import Path


def load_document(filepath: str) -> Document:
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"ファイルが見つかりません: {filepath}")
    if path.suffix.lower() != '.docx':
        raise ValueError(f"対応していない形式です（.docxのみ対応）: {filepath}")
    return Document(filepath)


def get_paragraphs(doc: Document) -> list:
    return doc.paragraphs


def get_all_text(doc: Document) -> str:
    return '\n'.join(p.text for p in doc.paragraphs)
