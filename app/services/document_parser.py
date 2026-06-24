import PyPDF2
import docx
import io

def extract_text(file_bytes: bytes, filename: str) -> str:

    if filename.endswith(".pdf"):
        reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
        # Extraer texto de todas las páginas y unirlo en un solo string
        return "\n".join([page.extract_text() for page in reader.pages])

    elif filename.endswith(".docx"):
        doc = docx.Document(io.BytesIO(file_bytes))
        # Extraer texto de cada párrafo
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])

    else:
        raise ValueError("❌ This format is not accepted")