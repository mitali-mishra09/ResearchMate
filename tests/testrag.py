
from backend.ragpipeline import run_rag_pipeline

# Research paper path
pdf_path = "data/rp.pdf"

# Ask a question
question = "What is the role of machine learning in cancer diagnosis?"

# Run the complete RAG pipeline
result = run_rag_pipeline(pdf_path, question)

print("\n" + "=" * 60)
print("RESEARCHMATE FINAL OUTPUT")
print("=" * 60)

print("\nQUESTION:")
print(result["question"])

print("\nANSWER:")
print(result["answer"])

print("\nRETRIEVED SOURCES:")

for chunk in result["retrieved_chunks"]:
    print(
        f"\nPage: {chunk['page']} | "
        f"Similarity: {chunk['similarity']:.4f}"
    )
    print(chunk["text"][:300])
