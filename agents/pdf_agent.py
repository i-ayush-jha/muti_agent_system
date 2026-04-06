import re
from PyPDF2 import PdfReader
from agents.text_agent import process_text
import io

def clean_text(text):
    # Remove code-like lines
    text = re.sub(r'\bvoid\b.*', '', text)
    text = re.sub(r'#include.*', '', text)
    text = re.sub(r'import .*', '', text)
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    return text

def process_pdf(file_bytes: bytes):
    reader = PdfReader(io.BytesIO(file_bytes))
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    text = clean_text(text)

    return {
        "type": "pdf",
        "result": process_text(text)
    }