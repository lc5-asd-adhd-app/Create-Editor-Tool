from docx import Document
from pathlib import Path


def save_document(doc: Document, original_filepath: str, suffix: str = '_修正版') -> str:
    original = Path(original_filepath)
    output_path = original.parent / f"{original.stem}{suffix}{original.suffix}"
    doc.save(str(output_path))
    return str(output_path)
