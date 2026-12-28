
import os
import json
import hashlib

from backend.pdfprocessor import extract_text_from_pdf
from backend.textchunker import create_document_chunks
from backend.embeddings import (
    generate_embeddings,
    generate_query_embedding
)
from backend.vectorstore import (
    create_vector_store,
    search_similar_chunks,
    save_vector_store,
    load_vector_store
)
from backend.llm import generate_answer


# --------------------------------------------------
# 1. CALCULATE PDF HASH
# --------------------------------------------------

def calculate_file_hash(pdf_path):

    sha256 = hashlib.sha256()

    with open(pdf_path, "rb") as file:

        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()


# --------------------------------------------------
# 2. CREATE OR LOAD DOCUMENT INDEX
# --------------------------------------------------

def ensure_document_index(pdf_path):

    file_hash = calculate_file_hash(pdf_path)

    storage_dir = os.path.join(
        "vector_db",
        file_hash
    )

    os.makedirs(storage_dir, exist_ok=True)

    index_path = os.path.join(
        storage_dir,
        "research_paper.index"
    )

    chunks_path = os.path.join(
        storage_dir,
        "chunks.pkl"
    )

    metadata_path = os.path.join(
        storage_dir,
        "metadata.json"
    )

    saved_hash = None

    if os.path.exists(metadata_path):

        with open(metadata_path, "r") as file:
            metadata = json.load(file)

            saved_hash = metadata.get("file_hash")

    # Check for an existing valid index
    if (
        os.path.exists(index_path)
        and os.path.exists(chunks_path)
        and saved_hash == file_hash
    ):

        print("\nLoading saved document index...")

        index, chunks = load_vector_store(
            index_path,
            chunks_path
        )

        print(f"Loaded {len(chunks)} chunks.")
        print(f"Loaded {index.ntotal} vectors.")

        return index, chunks

    # Process a new document
    print("\nProcessing research paper...")

    pages = extract_text_from_pdf(pdf_path)

    if not pages:
        raise ValueError(
            "No readable text was extracted from the PDF."
        )

    print(f"Extracted {len(pages)} pages.")

    print("\nCreating document chunks...")

    chunks = create_document_chunks(pages)

    if not chunks:
        raise ValueError(
            "No text chunks were created from the PDF."
        )

    print(f"Created {len(chunks)} chunks.")

    print("\nGenerating embeddings...")

    embeddings = generate_embeddings(chunks)

    print(f"Generated embeddings: {embeddings.shape}")

    print("\nCreating FAISS index...")

    index = create_vector_store(embeddings)

    print(f"Stored {index.ntotal} vectors.")

    print("\nSaving document index...")

    save_vector_store(
        index,
        chunks,
        index_path,
        chunks_path
    )

    with open(metadata_path, "w") as file:

        json.dump(
            {
                "file_hash": file_hash,
                "pdf_name": os.path.basename(pdf_path)
            },
            file,
            indent=4
        )

    print("Document metadata saved successfully.")

    return index, chunks


# --------------------------------------------------
# 3. RUN RAG QUESTION-ANSWERING PIPELINE
# --------------------------------------------------

def run_rag_pipeline(pdf_path, question):

    # Load or create the document index
    index, chunks = ensure_document_index(pdf_path)

    # Generate query embedding
    print("\nGenerating query embedding...")

    query_embedding = generate_query_embedding(question)

    # Retrieve relevant chunks
    print("\nSearching for relevant chunks...")

    retrieved_chunks = search_similar_chunks(
        query_embedding,
        index,
        chunks,
        k=5
    )

    print(
        f"Retrieved {len(retrieved_chunks)} relevant chunks."
    )

    # Generate answer using Gemini
    print("\nGenerating answer with Gemini...")

    answer = generate_answer(
        question,
        retrieved_chunks
    )

    return {
        "question": question,
        "answer": answer,
        "retrieved_chunks": retrieved_chunks
    }
