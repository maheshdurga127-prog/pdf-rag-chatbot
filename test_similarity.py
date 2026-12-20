
import numpy as np

from src.pdf_loader import extract_pdf_text
from src.text_splitter import split_documents
from src.embeddings import (
    load_embedding_model,
    generate_embeddings
)


# Extract PDF text
documents = extract_pdf_text("data/sample.pdf")

# Split text into chunks
chunks = split_documents(documents)

# Load embedding model
model = load_embedding_model()

# Generate document vectors
vectors = generate_embeddings(chunks, model)

# Get the user's question
question = input("Enter your question: ")

# Generate question vector
question_vector = model.embed_query(question)

# Calculate similarity scores
results = []

for chunk, vector in zip(chunks, vectors):

    score = np.dot(question_vector, vector)

    results.append({
        "chunk_id": chunk["chunk_id"],
        "page": chunk["page"],
        "source": chunk["source"],
        "text": chunk["text"],
        "score": float(score)
    })

# Sort results by similarity score
results.sort(
    key=lambda item: item["score"],
    reverse=True
)

# Display ranked results
print("\nQuestion:", question)

for result in results:
    print("\n" + "=" * 50)
    print("Chunk ID:", result["chunk_id"])
    print("Page:", result["page"])
    print("Source:", result["source"])
    print("Similarity score:", round(result["score"], 4))
    print("Text:", result["text"])
