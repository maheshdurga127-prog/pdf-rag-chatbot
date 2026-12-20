
from src.pdf_loader import extract_pdf_text
from src.text_splitter import split_documents
from src.embeddings import (
    load_embedding_model,
    generate_embeddings
)


# Step 1: Extract PDF text
documents = extract_pdf_text("data/sample.pdf")

# Step 2: Split text into chunks
chunks = split_documents(documents)

# Step 3: Load the embedding model
model = load_embedding_model()

# Step 4: Generate embeddings
vectors = generate_embeddings(chunks, model)

# Display results
print("Total pages:", len(documents))
print("Total chunks:", len(chunks))
print("Total vectors:", len(vectors))
print("Embedding dimension:", len(vectors[0]))

for chunk, vector in zip(chunks, vectors):
    print("\n" + "=" * 50)
    print("Chunk ID:", chunk["chunk_id"])
    print("Page:", chunk["page"])
    print("Source:", chunk["source"])
    print("Text preview:", chunk["text"][:100])
    print("Vector dimension:", len(vector))
    print("First 5 values:", vector[:5])
