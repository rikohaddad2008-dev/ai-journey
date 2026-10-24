import random
from pathlib import Path
from docx import Document

script_dir = Path(__file__).resolve().parent
doc_path = script_dir / "quotes.docx"

if not doc_path.exists():
    raise FileNotFoundError(f"Could not find Word document at: {doc_path}")

doc = Document(doc_path)
quotes = [paragraph.text.strip() for paragraph in doc.paragraphs if paragraph.text.strip()]

if quotes:
    print(random.choice(quotes))
else:
    print("No quotes found.")