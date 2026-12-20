
from src.embeddings import load_embedding_model
from src.llm import load_llm
from src.rag_pipeline import (
    process_pdf,
    ask_question
)


# Initialize the models
print("Loading embedding model...")
embedding_model = load_embedding_model()

print("Initializing Groq LLM...")
llm = load_llm()

# Process the PDF only once
print("\nProcessing PDF...")

document_store = process_pdf(
    "data/sample.pdf",
    embedding_model
)

print("\nPDF processed successfully!")
print("Total pages:", document_store["total_pages"])
print("Total chunks:", document_store["total_chunks"])
print("Indexed vectors:", document_store["index"].ntotal)

print("\nPDF AI Chatbot is ready!")
print("Type 'exit' or 'quit' to stop.")

# Accept multiple questions
while True:

    question = input("\nEnter your question: ").strip()

    # Exit the chatbot
    if question.lower() in ("exit", "quit"):
        print("Chatbot closed.")
        break

    # Handle empty questions
    if not question:
        print("Please enter a valid question.")
        continue

    print("\nGenerating answer...")

    # Use the existing document store
    response = ask_question(
    question,
    document_store,
    embedding_model,
    llm
)

    # Display the generated answer
    print("\n" + "=" * 50)
    print("AI ANSWER")
    print("=" * 50)
    print(response["answer"])

    # Display retrieved sources
    print("\n" + "=" * 50)
    print("RETRIEVED SOURCES")
    print("=" * 50)

    for number, source in enumerate(
        response["sources"],
        start=1
    ):
        print(
            f"[Source {number}] "
            f"{source['source']} | "
            f"Page {source['page']} | "
            f"Chunk {source['chunk_id']} | "
            f"Score: {source['score']:.4f}"
        )

    print(
        "\nContext length:",
        response["context_length"],
        "characters"
    )
