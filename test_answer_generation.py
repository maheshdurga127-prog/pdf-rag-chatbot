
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
from src.llm import (
    load_llm,
    build_context,
    generate_answer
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

# Step 6: Load Groq language model
llm = load_llm()

print("\nPDF processed successfully!")
print("Total pages:", len(documents))
print("Total chunks:", len(chunks))
print("Indexed vectors:", index.ntotal)

# Step 7: Accept user question
question = input("\nEnter your question: ")

# Step 8: Generate question embedding
question_vector = model.embed_query(question)

# Step 9: Retrieve relevant chunks
results = search_vector_index(
    index,
    question_vector,
    chunks,
    k=3
)

# Step 10: Build document context
context = build_context(results)

print("\nRetrieved chunks:", len(results))
print("Context length:", len(context), "characters")
print("Generating answer...")

# Step 11: Generate AI answer
answer = generate_answer(
    question,
    context,
    llm
)

# Step 12: Display answer
print("\n" + "=" * 50)
print("AI ANSWER")
print("=" * 50)
print(answer)

# Step 13: Display retrieved sources
print("\n" + "=" * 50)
print("RETRIEVED SOURCES")
print("=" * 50)

for number, result in enumerate(results, start=1):
    print(
        f"[Source {number}] "
        f"{result['source']} | "
        f"Page {result['page']} | "
        f"Chunk {result['chunk_id']} | "
        f"Score: {result['score']:.4f}"
    )
