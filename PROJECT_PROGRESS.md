
# PDF RAG AI Chatbot - Project Progress

## Project Goal
Build a PDF question-answering chatbot using
Retrieval-Augmented Generation (RAG).

## Technology Stack
- Python 3.11
- Groq API
- LangChain
- HuggingFace Embeddings
- FAISS
- PyPDF
- Streamlit
- Git and GitHub

## Development Environment
- Operating System: Windows
- Editor: VS Code
- Terminal: Git Bash (UCRT64)
- Virtual Environment: .venv
- Git Branch: main

## Completed
- Python and pip verified
- Git installed and configured
- Virtual environment created and activated
- Git repository initialized
- .gitignore created
- First Git commit created
- GitHub repository created
- GitHub authentication configured
- Initial project pushed to GitHub

## Current Stage
Environment and GitHub setup completed.

## Next Steps
1. Create project documentation.
2. Install Python dependencies.
3. Implement PDF text extraction.
4. Implement text chunking.
5. Generate embeddings.
6. Build FAISS vector database.
7. Integrate Groq API.
8. Build Streamlit interface.
9. Test and improve chatbot.
10. Prepare final README and resume description.

## Important Security Rules
- Never commit .env files.
- Never expose API keys.
- Never upload private PDFs.
- Keep .venv out of Git.


## Phase 2: Dependency Setup - Completed

- Upgraded pip inside the virtual environment.
- Installed required project dependencies.
- Removed deprecated langchain-community package.
- Selected native FAISS for vector similarity search.
- Verified dependency compatibility using pip check.
- Successfully tested all required library imports.
- Created requirements.txt and requirements-lock.txt.

## Phase 3: Groq API Configuration - Completed

- Created a Groq API key.
- Configured environment variables using python-dotenv.
- Verified that .env is ignored by Git.
- Integrated Groq with LangChain using ChatGroq.
- Successfully tested the openai/gpt-oss-20b model.
- Received an AI-generated response through the API.
- Created .env.example for configuration documentation.

## Next Phase

- PDF text extraction using PyPDF.
- Preserve page numbers for source citations.
- Handle empty and invalid PDF documents.


## Phase 4: PDF Text Extraction - Completed

- Created a modular project structure using src and data folders.
- Created a Python package using __init__.py.
- Implemented PDF text extraction using PyPDF.
- Preserved page numbers and source filenames as metadata.
- Implemented file existence and extension validation.
- Added handling for encrypted PDFs and PDF reading errors.
- Added validation for PDFs without extractable text.
- Successfully tested valid PDF extraction.
- Successfully tested missing file validation.
- Verified that sample PDF documents are ignored by Git.

### Current Limitations

- Scanned PDFs requiring OCR are not supported.
- Encrypted PDFs are not supported.
- Additional edge-case testing is pending.

## Next Phase

- Implement text chunking.
- Understand chunk size and chunk overlap.
- Preserve metadata across chunks.
- Prepare text chunks for embedding generation.


## Phase 5: Text Chunking - Completed

- Implemented a reusable text chunking module.
- Used RecursiveCharacterTextSplitter.
- Configured chunk size of 500 characters.
- Configured chunk overlap of 100 characters.
- Preserved source filename and page metadata.
- Assigned sequential chunk IDs.
- Successfully generated 7 chunks from a 2-page PDF.
- Verified chunk lengths and overlapping content.

### Current Limitations

- Chunking is performed independently for each page.
- Chunk size and overlap require further retrieval evaluation.


## Phase 6: Embedding Generation and Semantic Similarity - Completed

- Integrated HuggingFaceEmbeddings using LangChain.
- Configured sentence-transformers/all-MiniLM-L6-v2.
- Enabled local CPU execution.
- Enabled vector normalization.
- Implemented a reusable embedding generation module.
- Successfully generated 7 vectors from 7 text chunks.
- Verified 384 dimensions for every vector.
- Implemented cosine similarity using NumPy dot product.
- Implemented ranking based on similarity scores.
- Successfully retrieved the relevant chunk for a test question.
- Highest similarity score: 0.6444.
- Preserved the relationship between vectors and chunk metadata.

### Current Limitations

- Embeddings are currently stored in memory.
- Similarity search compares every document vector.
- Retrieval accuracy requires further testing.
- The embedding model is primarily English-oriented.


## Phase 7: FAISS Vector Indexing and Retrieval - Completed

- Implemented native FAISS vector indexing.
- Created a reusable vector_store.py module.
- Used IndexFlatIP for inner product similarity search.
- Converted embedding vectors into NumPy float32 arrays.
- Successfully indexed 7 document embeddings.
- Verified index dimension of 384.
- Implemented top-k similarity search.
- Added input validation for index and query dimensions.
- Preserved original text and source metadata.
- Successfully retrieved the top 3 relevant chunks.
- Verified FAISS results against NumPy similarity search.
- Retrieved Chunk 5 with a similarity score of 0.6444.
- Confirmed matching rankings and similarity scores.

### Current Limitations

- FAISS index is stored in memory.
- IndexFlatIP performs exhaustive similarity search.
- Top-k is initially configured as 3.
- Retrieval accuracy requires broader evaluation.
- No relevance threshold is implemented yet.
- LLM answer generation is not yet connected.

## Next Phase

- Understand Retrieval-Augmented Generation.
- Prepare context from retrieved document chunks.
- Implement prompt engineering.
- Integrate retrieval with the Groq LLM.
- Generate document-grounded answers.
- Handle questions with insufficient document information.
- Include source references in generated answers.


## Phase 8: RAG Pipeline and Answer Generation

Status: Completed - initial implementation

### Implemented Features

- Structured context preparation from retrieved chunks.
- Groq LLM integration for document-grounded answers.
- Prompt engineering using system and human messages.
- Source-based answer generation.
- Instructions to avoid unsupported answers.
- Basic prompt injection mitigation instructions.
- Reusable PDF processing and question-answering functions.
- In-memory document store containing chunks and FAISS index.
- Multiple-question command-line chatbot.
- Reuse of embedding model and document index.
- Empty question validation and exit commands.
- Configurable top-k retrieval.

### Retrieval Optimization

During testing, the chatbot failed to answer a question
about Arjun's age because the relevant chunk was ranked
fifth and the initial top-k value was three.

The similarity rankings were investigated using the
existing local semantic similarity testing script.

The top-k value was increased from 3 to 5.

Results for the age question:

- Before optimization: Insufficient document context.
- After optimization: Arjun is 28 years old.
- Correct citation: Source 5, Chunk 2, Page 2.
- Context length before: 1468 characters.
- Context length after: 2466 characters.
- Recall@3: 0%.
- Recall@5: 100%.

The default top-k value is now 5 and remains configurable.

### Testing Results

- Context preparation verified.
- Document-grounded answer generation verified.
- Unsupported question handling verified.
- Multiple-question functionality verified.
- Empty input handling verified.
- Document index reuse verified.
- Exit functionality verified.
- Age-question retrieval failure resolved.

### Current Limitations

- Increasing top-k increases context consumption.
- Retrieval accuracy requires broader evaluation.
- All previous questions have not been retested with k=5.
- Embedding model may struggle with mixed-language text.
- Conversation history is not implemented.
- Citation formatting and validation require improvement.
- API error handling and token tracking are pending.
- Response caching is not implemented.
- Document store is maintained in memory.

### Next Phase

Phase 9: Streamlit User Interface

- PDF upload functionality.
- Document processing interface.
- Chat-based question input.
- AI answer display.
- Source reference display.
- Streamlit session state management.


---

## Phase 9: Streamlit Web Application

**Status:** Completed - Initial implementation

### Objective

Develop a user-friendly web interface for the existing
RAG-based PDF question-answering pipeline using Streamlit.

### Implemented Features

- Streamlit-based interactive web application.
- PDF upload through the sidebar.
- In-memory PDF processing using file-like objects.
- Backward compatibility with local PDF file paths.
- SHA-256-based document identification.
- Automatic document state reset when the uploaded PDF changes.
- Session State management for document storage and chat history.
- Embedding model caching using st.cache_resource.
- Lazy initialization of the Groq LLM client.
- Integration with the existing RAG backend.
- Document statistics including pages with text, chunks,
  and indexed vectors.
- Interactive chat interface using st.chat_input
  and st.chat_message.
- Chat history preservation across Streamlit reruns.
- Retrieved source display using expandable sections.
- Source filenames, page numbers, chunk IDs,
  similarity scores, and original text passages.
- Clear Chat functionality without reprocessing the PDF.
- Improved PDF processing error handling.
- Error message preservation in chat history.
- Visible data privacy notice.

### Performance Optimizations

- Reuse the embedding model across Streamlit reruns.
- Process and index each uploaded document only when required.
- Reuse the existing FAISS index for multiple questions.
- Initialize the Groq client only when needed.
- Avoid repeated inference requests when displaying chat history.
- Display stored retrieval results without additional API calls.

### Testing and Verification

- Verified local and uploaded PDF extraction compatibility.
- Verified Session State persistence across reruns.
- Verified embedding model caching and reuse.
- Successfully processed the sample PDF:
  - Pages with text: 2
  - Text chunks: 7
  - Indexed vectors: 7
- Verified factual and context-based question answering.
- Verified refusal to answer unsupported questions.
- Verified chat history preservation.
- Verified retrieved source display.
- Verified Clear Chat functionality.
- Verified document replacement and removal behavior.
- Verified data privacy notice visibility.
- Completed all 13 final manual integration checks.

### Issues Encountered and Resolved

1. Chat interface indentation issue:
   - Chat input was incorrectly placed inside the
     previous-message loop.
   - Corrected the indentation to create a single chat input
     after displaying previous messages.

2. Data privacy notice visibility:
   - The original st.caption notice was not sufficiently visible.
   - Replaced it with st.info for improved visibility.

### Current Limitations

- Chat history is displayed but is not yet used as
  conversational context.
- All retrieved sources are displayed, not only cited sources.
- Automatic citation validation is not implemented.
- Document indexes and chat history are stored in memory.
- Scanned PDFs without extractable text are not supported.
- Comprehensive API failure and invalid PDF testing is pending.
- API token usage tracking is not implemented.
- Retrieved document passages and user questions are
  transmitted to the Groq API during answer generation.

### Next Phase

Phase 10: Advanced Source Citations and Conversational Memory

- Normalize citation formats.
- Extract and validate cited source references.
- Distinguish cited sources from retrieved sources.
- Implement context-aware follow-up questions.
- Improve conversational retrieval.
- Optimize API usage and error handling.
