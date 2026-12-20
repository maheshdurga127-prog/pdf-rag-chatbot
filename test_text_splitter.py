
from src.pdf_loader import extract_pdf_text
from src.text_splitter import split_documents


documents = extract_pdf_text("data/sample.pdf")

chunks = split_documents(documents)

print("Total pages extracted:", len(documents))
print("Total chunks generated:", len(chunks))

for chunk in chunks:
    print("\n" + "=" * 50)
    print("Chunk ID:", chunk["chunk_id"])
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Chunk length:", len(chunk["text"]))
    print("Text:", chunk["text"])
