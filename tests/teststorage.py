
from backend.pdfprocessor import extract_text_from_pdf
from backend.textchunker import create_document_chunks
from backend.embeddings import generate_embeddings
from backend.vectorstore import (
    create_vector_store,
    save_vector_store,
    load_vector_store
)

# Step 1: Extract PDF text
pages = extract_text_from_pdf("data/rp.pdf")

# Step 2: Create chunks
chunks = create_document_chunks(pages)

print("Total chunks:", len(chunks))

# Step 3: Generate embeddings
embeddings = generate_embeddings(chunks)

# Step 4: Create FAISS index
index = create_vector_store(embeddings)

print("Vectors before saving:", index.ntotal)

# Step 5: Save index and chunks
save_vector_store(
    index,
    chunks,
    "vector_db/research_paper.index",
    "vector_db/chunks.pkl"
)

# Step 6: Load saved index and chunks
loaded_index, loaded_chunks = load_vector_store(
    "vector_db/research_paper.index",
    "vector_db/chunks.pkl"
)

print("Vectors after loading:", loaded_index.ntotal)
print("Chunks after loading:", len(loaded_chunks))

print("\nStorage test completed successfully!")
