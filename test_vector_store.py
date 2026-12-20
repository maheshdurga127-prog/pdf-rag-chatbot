
from src.pdf_loader import extract_pdf_text
from src.text_splitter import split_documents
from src.embeddings import (
    load_embedding_model,
    generate_embeddings
)
from src.vector_store import (
    create_vector_index,
    search_vector_index
)


# Step 1: Extract PDF text
documents = extract_pdf_text("data/sample.pdf")

# Step 2: Split text into chunks
chunks = split_documents(documents)

# Step 3: Load embedding model
model = load_embedding_model()

# Step 4: Generate document embeddings
vectors = generate_embeddings(chunks, model)

# Step 5: Create FAISS index
index = create_vector_index(vectors)

# Verify index
assert index.ntotal == len(chunks)
assert index.d == len(vectors[0])

print("Total indexed vectors:", index.ntotal)
print("Index dimension:", index.d)

# Step 6: Accept user question
question = input("\nEnter your question: ")

# Step 7: Generate question embedding
question_vector = model.embed_query(question)

# Step 8: Retrieve relevant chunks
results = search_vector_index(
    index,
    question_vector,
    chunks,
    k=3
)

# Step 9: Display results
print("\nQuestion:", question)
print("Total retrieved chunks:", len(results))

for rank, result in enumerate(results, start=1):

    print("\n" + "=" * 50)
    print("Rank:", rank)
    print("Chunk ID:", result["chunk_id"])
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Similarity score:", round(result["score"], 4))
    print("Text:", result["text"])
