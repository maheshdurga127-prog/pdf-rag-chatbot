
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
