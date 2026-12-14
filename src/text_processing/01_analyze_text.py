import regex
from datetime import datetime
from pathlib import Path
import re
import logging
from docling.document_extractor import DocumentExtractor
from docling.document_converter import DocumentConverter

logging.basicConfigconfig(level="",
                          fmt="",
                          datetime:"")

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data_src"
file_path = DATA_DIR / "history_corn.txt"

if not file_path.exists():
    raise FileExistsError("File Missing or Nor Found")
if file_path.suffix != ".txt":
    raise ValueError("Correct file type .txt not found")

doc = DocumentConverter().convert(file_path).document
text = doc.export_to_text()
print(text)
