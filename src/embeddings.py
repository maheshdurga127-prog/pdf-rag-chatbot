
from langchain_huggingface import HuggingFaceEmbeddings


def load_embedding_model():
    """
    Load the pretrained embedding model.
    """

    model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return model


def generate_embeddings(chunks, model):
    """
    Convert text chunks into embedding vectors.
    """

    if not chunks:
        raise ValueError("No text chunks available.")

    texts = [chunk["text"] for chunk in chunks]

    vectors = model.embed_documents(texts)

    return vectors
