
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents, chunk_size=500, chunk_overlap=100):
    """
    Split extracted PDF text into smaller chunks
    while preserving source and page metadata.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len
    )

    chunks = []

    for document in documents:
        text_chunks = splitter.split_text(document["text"])

        for text in text_chunks:
            chunks.append({
                "text": text,
                "page": document["page"],
                "source": document["source"],
                "chunk_id": len(chunks) + 1
            })

    return chunks
