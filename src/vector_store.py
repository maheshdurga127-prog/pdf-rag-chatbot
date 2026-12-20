
import faiss
import numpy as np


def create_vector_index(vectors):
    """
    Create a FAISS index from document embeddings.
    """

    if len(vectors) == 0:
        raise ValueError("No embedding vectors available.")

    # Convert vectors into a NumPy array
    vector_array = np.array(vectors, dtype=np.float32)

    # Validate the vector array
    if vector_array.ndim != 2:
        raise ValueError("Expected a two-dimensional array.")

    if vector_array.shape[1] == 0:
        raise ValueError("Embedding dimension cannot be zero.")

    # Determine embedding dimension
    dimension = vector_array.shape[1]

    # Create an inner product index
    index = faiss.IndexFlatIP(dimension)

    # Add document vectors to the index
    index.add(vector_array)

    return index

def search_vector_index(index, question_vector, chunks, k=3):
    """
    Search the FAISS index and return the most
    relevant text chunks with similarity scores.
    """

    if k <= 0:
        raise ValueError("k must be greater than zero.")

    if index.ntotal == 0:
        raise ValueError("The FAISS index is empty.")

    if index.ntotal != len(chunks):
        raise ValueError("Index and chunk counts do not match.")

    # Convert the question vector into a 2D array
    query_array = np.array(
        [question_vector],
        dtype=np.float32
    )

    # Validate the question embedding dimension
    if query_array.shape != (1, index.d):
        raise ValueError("Question embedding dimension mismatch.")

    # Prevent requesting more vectors than available
    k = min(k, index.ntotal)

    # Search the FAISS index
    scores, indices = index.search(query_array, k)

    results = []

    # Retrieve the original chunks
    for score, position in zip(scores[0], indices[0]):

        if position == -1:
            continue

        chunk = chunks[int(position)]

        results.append({
            "text": chunk["text"],
            "page": chunk["page"],
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "score": float(score)
        })

    return results
