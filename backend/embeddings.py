
from sentence_transformers import SentenceTransformer


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    """
    Convert document chunks into numerical embeddings.

    Args:
        chunks: List of dictionaries containing chunk text.

    Returns:
        Numerical embeddings as a NumPy array.
    """

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings



def generate_query_embedding(query):
    """
    Convert a user's question into a numerical embedding.
    """

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    return query_embedding
