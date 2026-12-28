

import faiss
import numpy as np
import pickle
import os


def create_vector_store(embeddings):
    """
    Create a FAISS index from document embeddings.
    """

    embeddings = np.asarray(embeddings, dtype=np.float32).copy()

    if embeddings.ndim != 2 or embeddings.shape[0] == 0:
        raise ValueError("Embeddings must be a non-empty 2D array.")

    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    return index


def search_similar_chunks(query_embedding, index, chunks, k=5):
    """
    Search for the most relevant document chunks.
    """

    if index.ntotal == 0 or not chunks:
        return []

    query_embedding = np.asarray(
        query_embedding, dtype=np.float32
    ).reshape(1, -1).copy()

    if query_embedding.shape[1] != index.d:
        raise ValueError("Query embedding dimension does not match index.")

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(
        query_embedding,
        min(k, index.ntotal)
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "chunk_id": chunks[idx]["chunk_id"],
            "page": chunks[idx]["page"],
            "text": chunks[idx]["text"],
            "similarity": float(score)
        })

    return results


def save_vector_store(index, chunks, index_path, chunks_path):
    """
    Save FAISS index and document chunks locally.
    """

    os.makedirs(os.path.dirname(index_path) or ".", exist_ok=True)
    os.makedirs(os.path.dirname(chunks_path) or ".", exist_ok=True)

    faiss.write_index(index, index_path)

    with open(chunks_path, "wb") as file:
        pickle.dump(chunks, file)

    print("FAISS index and chunks saved successfully.")


def load_vector_store(index_path, chunks_path):
    """
    Load previously saved FAISS index and chunks.
    """

    if not os.path.exists(index_path):
        raise FileNotFoundError(f"Index not found: {index_path}")

    if not os.path.exists(chunks_path):
        raise FileNotFoundError(f"Chunks not found: {chunks_path}")

    index = faiss.read_index(index_path)

    with open(chunks_path, "rb") as file:
        chunks = pickle.load(file)

    if index.ntotal != len(chunks):
        raise ValueError("FAISS index and chunk count do not match.")

    print("FAISS index and chunks loaded successfully.")

    return index, chunks
