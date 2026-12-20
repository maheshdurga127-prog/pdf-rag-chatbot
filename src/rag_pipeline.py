
from src.pdf_loader import extract_pdf_text
from src.text_splitter import split_documents
from src.embeddings import generate_embeddings
from src.vector_store import (
    create_vector_index,
    search_vector_index
)
from src.llm import (
    build_context,
    generate_answer
)


def process_pdf(file_path, embedding_model):
    """
    Process a PDF and create a searchable
    document index.
    """

    # Extract PDF text
    documents = extract_pdf_text(file_path)

    # Split documents into chunks
    chunks = split_documents(documents)

    # Generate document embeddings
    vectors = generate_embeddings(
        chunks,
        embedding_model
    )

    # Create FAISS vector index
    index = create_vector_index(vectors)

    # Store processed document information
    document_store = {
        "chunks": chunks,
        "index": index,
        "total_pages": len(documents),
        "total_chunks": len(chunks)
    }

    return document_store


def ask_question(
    question,
    document_store,
    embedding_model,
    llm,
    k=5
):
    """
    Retrieve relevant document chunks and
    generate a grounded AI answer.
    """

    # Validate the question
    if not question.strip():
        raise ValueError("Question cannot be empty.")

    # Retrieve stored document information
    chunks = document_store["chunks"]
    index = document_store["index"]

    # Generate question embedding
    question_vector = embedding_model.embed_query(
        question
    )

    # Retrieve relevant document chunks
    results = search_vector_index(
        index,
        question_vector,
        chunks,
        k=k
    )

    # Prepare document context
    context = build_context(results)

    # Generate AI answer
    answer = generate_answer(
        question,
        context,
        llm
    )

    # Return answer and retrieval information
    return {
        "question": question,
        "answer": answer,
        "sources": results,
        "context_length": len(context)
    }
