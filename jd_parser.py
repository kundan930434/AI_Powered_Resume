import fitz
from docx import Document
from io import BytesIO


def extract_text_from_upload(uploaded_file):
    """
    Extract text from PDF, DOCX or TXT file.
    """

    file_name = uploaded_file.name.lower()
    file_data = uploaded_file.getvalue()

    # PDF
    if file_name.endswith(".pdf"):
        document = fitz.open(
            stream=file_data,
            filetype="pdf"
        )

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text

    # DOCX
    elif file_name.endswith(".docx"):
        document = Document(
            BytesIO(file_data)
        )

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        return text

    # TXT
    elif file_name.endswith(".txt"):
        return file_data.decode(
            "utf-8",
            errors="ignore"
        )

    else:
        raise ValueError(
            "Unsupported file format. "
            "Use PDF, DOCX or TXT."
        )