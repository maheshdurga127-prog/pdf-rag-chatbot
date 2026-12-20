
import hashlib

import streamlit as st

from src.embeddings import load_embedding_model
from src.llm import load_llm
from src.rag_pipeline import process_pdf, ask_question


# Configure the browser page
st.set_page_config(
    page_title="PDF AI Chatbot",
    page_icon="📄",
    layout="wide"
)


# Cache the embedding model
@st.cache_resource
def get_embedding_model():
    """
    Load the embedding model once and reuse
    it across Streamlit reruns.
    """

    print("Initializing embedding model...")

    model = load_embedding_model()

    print("Embedding model initialized successfully!")

    return model


# Initialize the LLM client once per session
def get_llm():

    if "llm" not in st.session_state:

        print("Initializing Groq LLM client...")

        st.session_state.llm = load_llm()

        print("Groq LLM client initialized successfully!")

    return st.session_state.llm


# Initialize session state variables
if "document_store" not in st.session_state:
    st.session_state.document_store = None

if "document_processed" not in st.session_state:
    st.session_state.document_processed = False

if "uploaded_file_id" not in st.session_state:
    st.session_state.uploaded_file_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# Reset document-specific session state
def reset_document_state():

    st.session_state.document_store = None

    st.session_state.document_processed = False

    st.session_state.messages = []


# Display retrieved document sources
def display_sources(sources):
    """
    Display retrieved PDF passages and
    their associated metadata.
    """

    if not sources:
        return

    with st.expander(
        f"Retrieved Sources ({len(sources)})",
        expanded=False
    ):

        st.caption(
            "These passages were retrieved from the PDF "
            "and provided to the AI as context. "
            "Not every passage necessarily supports the answer."
        )

        for number, source in enumerate(
            sources,
            start=1
        ):

            st.subheader(f"Source {number}")

            st.write("File:", source["source"])

            st.write("Page:", source["page"])

            st.write("Chunk ID:", source["chunk_id"])

            st.write(
                "Similarity Score:",
                f"{source['score']:.4f}"
            )

            st.caption("Retrieved Text")

            st.text(source["text"])

            if number < len(sources):

                st.divider()


# Display the application title
st.title("📄 PDF AI Chatbot")

st.write(
    "Upload a PDF document and ask questions "
    "about its content using artificial intelligence."
)


# Create the sidebar
with st.sidebar:

    st.header("Document Settings")

        # Display data privacy information
    st.info(
        "PDF processing and embeddings run on the "
        "application server. Retrieved document passages "
        "and your questions are sent to Groq AI to "
        "generate answers. Avoid uploading sensitive "
        "or confidential documents."
    )

    # Accept PDF uploads
    uploaded_file = st.file_uploader(
        "Upload a PDF document",
        type=["pdf"]
    )

    if uploaded_file is not None:

        # Generate a unique document identifier
        file_hash = hashlib.sha256(
            uploaded_file.getvalue()
        ).hexdigest()

        current_file_id = (
            uploaded_file.name,
            file_hash
        )

        # Reset state when the document changes
        if current_file_id != st.session_state.uploaded_file_id:

            reset_document_state()

            st.session_state.uploaded_file_id = current_file_id

        # Display file information
        st.success("PDF uploaded successfully!")

        st.write("File name:", uploaded_file.name)

        st.write(
            "File size:",
            round(uploaded_file.size / 1024, 2),
            "KiB"
        )

        st.write("File type:", uploaded_file.type)

        st.divider()

        # Process the uploaded PDF
        if st.button(
            "Process PDF",
            disabled=st.session_state.document_processed
        ):

            reset_document_state()

            try:

                with st.spinner("Processing PDF..."):

                    # Retrieve the cached embedding model
                    embedding_model = get_embedding_model()

                    # Execute the RAG document pipeline
                    document_store = process_pdf(
                        uploaded_file,
                        embedding_model
                    )

                    # Save the processed document
                    st.session_state.document_store = document_store

                    st.session_state.document_processed = True

                print(
                    "PDF processed successfully:",
                    uploaded_file.name
                )

                st.rerun()

            except ValueError as error:

                reset_document_state()

                st.error(str(error))

            except Exception as error:

                reset_document_state()

                st.error(
                    "Unable to process the PDF. "
                    "Please try another document."
                )

                print("PDF processing failed:", error)

        # Display document statistics
        if st.session_state.document_processed:

            store = st.session_state.document_store

            st.success("PDF processed successfully!")

            st.subheader("Document Statistics")

            st.metric(
                "Pages with text",
                store["total_pages"]
            )

            st.metric(
                "Text Chunks",
                store["total_chunks"]
            )

            st.metric(
                "Indexed Vectors",
                store["index"].ntotal
            )

            st.divider()

            # Clear chat without reprocessing the PDF
            if st.button(
                "Clear Chat",
                use_container_width=True
            ):

                st.session_state.messages = []

                st.rerun()

    else:

        # Clear state when the PDF is removed
        reset_document_state()

        st.session_state.uploaded_file_id = None


# Display the main application status
if uploaded_file is None:

    st.info(
        "Please upload a PDF document "
        "using the sidebar to get started."
    )

elif not st.session_state.document_processed:

    st.info(
        "Click Process PDF in the sidebar "
        "to prepare your document."
    )

else:

    st.success(
        "Your document is processed and ready "
        "for question answering."
    )

    # Display previous chat messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            # Display error messages appropriately
            if message.get("is_error", False):

                st.error(message["content"])

            else:

                st.markdown(message["content"])

            # Display sources for assistant messages
            if message["role"] == "assistant":

                display_sources(
                    message.get("sources", [])
                )

    # Accept a new question
    question = st.chat_input(
        "Ask a question about your PDF..."
    )

    if question and question.strip():

        question = question.strip()

        # Save the user message
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        # Display the user message
        with st.chat_message("user"):

            st.markdown(question)

        # Generate and display the assistant response
        with st.chat_message("assistant"):

            try:

                with st.spinner("Generating answer..."):

                    # Retrieve the existing models
                    embedding_model = get_embedding_model()

                    llm = get_llm()

                    # Execute the RAG question-answering pipeline
                    response = ask_question(
                        question,
                        st.session_state.document_store,
                        embedding_model,
                        llm
                    )

                    answer = response["answer"]

                # Display the generated answer
                st.markdown(answer)

                # Display retrieved document sources
                display_sources(response["sources"])

                # Save the assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": response["sources"]
                })

                print("Answer generated successfully.")

                print(
                    "Retrieved sources:",
                    len(response["sources"])
                )

                print(
                    "Context length:",
                    response["context_length"],
                    "characters"
                )

            except Exception as error:

                error_message = (
                    "Unable to generate an answer. "
                    "Please try again."
                )

                st.error(error_message)

                # Preserve the error in chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": [],
                    "is_error": True
                })

                print("Answer generation failed:", error)
