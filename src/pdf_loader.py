
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError


def extract_pdf_text(file_path):
    """
    Extract text from a PDF while preserving
    page numbers and source filename.
    """

    file_path = Path(file_path)

    # Check whether the file exists
    if not file_path.is_file():
        raise FileNotFoundError("PDF file not found.")

    # Check the file extension
    if file_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    documents = []

    try:
        reader = PdfReader(file_path)

        # Check for password protection
        if reader.is_encrypted:
            raise ValueError(
                "Password-protected PDFs are not supported."
            )

        # Extract text from every page
        for page_number, page in enumerate(
            reader.pages, start=1
        ):
            text = page.extract_text()

            if text and text.strip():
                documents.append({
                    "text": text.strip(),
                    "page": page_number,
                    "source": file_path.name
                })

    except PdfReadError as error:
        raise ValueError(
            "Unable to read the PDF file."
        ) from error

    # Check whether any text was extracted
    if not documents:
        raise ValueError(
            "No extractable text found in the PDF."
        )

    return documents
