
from io import BytesIO
from pathlib import Path
from src.pdf_loader import extract_pdf_text


# Read the existing PDF as binary data
pdf_bytes = Path("data/sample.pdf").read_bytes()

# Simulate a Streamlit uploaded file
uploaded_file = BytesIO(pdf_bytes)

# Assign the original filename
uploaded_file.name = "sample.pdf"

# Extract text using the updated PDF loader
documents = extract_pdf_text(uploaded_file)

# Display extraction results
print("Uploaded PDF processed successfully!")
print("Total extracted pages:", len(documents))

for document in documents:

    print("\n" + "=" * 50)
    print("Source:", document["source"])
    print("Page:", document["page"])
    print("Text preview:", document["text"][:200])

# Compare against local file extraction
local_documents = extract_pdf_text("data/sample.pdf")

assert documents == local_documents

print("\nBoth extraction methods produced identical results!")
