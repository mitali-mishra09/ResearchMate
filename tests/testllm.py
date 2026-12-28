
from backend.llm import generate_answer

# Sample question
question = "What is the role of machine learning in cancer diagnosis?"

# Sample retrieved research excerpts
retrieved_chunks = [
    {
        "chunk_id": 32,
        "page": 7,
        "text": (
            "Using machine learning, researchers achieved a 97% "
            "accuracy rate in diagnosing two common types of lung "
            "cancer by analyzing tissue sample slides. The algorithm "
            "detected genetic changes associated with cancer."
        )
    }
]

# Generate answer
print("\nTesting ResearchMate Gemini integration...\n")

answer = generate_answer(question, retrieved_chunks)

print("QUESTION:")
print(question)

print("\nGENERATED ANSWER:")
print(answer)
