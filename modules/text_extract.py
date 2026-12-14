from io import BytesIO
from pypdf import PdfReader
from docx import Document

def extract_file(uploaded_file):
    name = uploaded_file.name
    suffix = name.lower().rsplit(".", 1)[-1]
    raw = uploaded_file.getvalue()

    if suffix == "pdf":
        reader = PdfReader(BytesIO(raw))
        pages = []
        for page_no, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                pages.append({"text": text, "page": page_no})
        return pages
    if suffix == "txt":
        return [{"text": raw.decode("utf-8", errors="replace"), "page": None}]
    if suffix == "docx":
        doc = Document(BytesIO(raw))
        text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        return [{"text": text, "page": None}]
    raise ValueError(f"Unsupported file type: {suffix}")
