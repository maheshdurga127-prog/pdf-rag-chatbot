
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError


def extract_pdf_text(pdf_input):
    """
    Extract text from a PDF while preserving
    page numbers and source filename.

    Supports local file paths and uploaded
    file-like objects.
    """

    # Handle local PDF file paths
    if isinstance(pdf_input, (str, Path)):

        file_path = Path(pdf_input)

        # Check whether the file exists
        if not file_path.is_file():
            raise FileNotFoundError("PDF file not found.")

        source_name = file_path.name
        pdf_source = file_path

    # Handle uploaded file-like objects
    elif (
        hasattr(pdf_input, "read")
        and hasattr(pdf_input, "seek")
        and hasattr(pdf_input, "name")
    ):

        source_name = pdf_input.name

        # Reset the file reading position
        pdf_input.seek(0)

        pdf_source = pdf_input

    # Reject unsupported input types
    else:
        raise TypeError("Unsupported PDF input type.")

    # Validate the file extension
    if Path(source_name).suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    documents = []

    try:

        reader = PdfReader(pdf_source)

        # Check for password protection
        if reader.is_encrypted:
            raise ValueError(
                "Password-protected PDFs are not supported."
            )

        # Extract text from every page
        for page_number, page in enumerate(
            reader.pages,
            start=1
        ):

            text = page.extract_text()

            if text and text.strip():

                documents.append({
                    "text": text.strip(),
                    "page": page_number,
                    "source": source_name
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
