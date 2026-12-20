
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
from src.llm import build_context


# Extract PDF text
documents = extract_pdf_text("data/sample.pdf")

# Split text into chunks
chunks = split_documents(documents)

# Load the embedding model
model = load_embedding_model()

# Generate document embeddings
vectors = generate_embeddings(chunks, model)

# Create FAISS index
index = create_vector_index(vectors)

# Accept user question
question = input("Enter your question: ")

# Generate question embedding
question_vector = model.embed_query(question)

# Retrieve relevant chunks
results = search_vector_index(
    index,
    question_vector,
    chunks,
    k=3
)

# Build the context
context = build_context(results)

# Display the formatted context
print("\nQuestion:", question)
print("Retrieved chunks:", len(results))
print("Context length:", len(context), "characters")
print("\n" + "=" * 50)
print("GENERATED CONTEXT")
print("=" * 50)
print(context)
