
from src.pdf_loader import extract_pdf_text

documents = extract_pdf_text("data/sample.pdf")

print("Total pages extracted:", len(documents))

for document in documents:
    print("\n" + "=" * 50)
    print("Source:", document["source"])
    print("Page:", document["page"])
    print("Text:", document["text"][:500])
