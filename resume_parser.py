import PyPDF2
from docx import Document


def extract_text(file_path):
    text = ""

    if file_path.endswith(".pdf"):
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                if page.extract_text():
                    text += page.extract_text()

    elif file_path.endswith(".docx"):
        document = Document(file_path)
        for para in document.paragraphs:
            text += para.text + "\n"

    return text.lower()

