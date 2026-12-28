
import os
import time

from dotenv import load_dotenv
from google import genai


# --------------------------------------------------
# 1. LOAD GEMINI API KEY
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key not found. Check your .env file."
    )

client = genai.Client(api_key=api_key)


# --------------------------------------------------
# 2. GENERATE ANSWER USING GEMINI
# --------------------------------------------------

def generate_answer(question, retrieved_chunks):

    if not retrieved_chunks:
        return (
            "No relevant information was found "
            "in the research paper."
        )

    # Prepare context from retrieved chunks
    context = ""

    for chunk in retrieved_chunks:

        context += (
            f"\n\n[Page {chunk['page']} | "
            f"Chunk ID: {chunk['chunk_id']}]\n"
            f"{chunk['text']}"
        )

    # --------------------------------------------------
    # 3. RESEARCHMATE PROMPT
    # --------------------------------------------------

    prompt = f"""
You are ResearchMate, an AI research paper assistant.

Answer the user's question using ONLY the research paper
excerpts provided below.

STRICT RULES:

1. Use only information present in the provided excerpts.
2. Never invent facts, statistics, research findings, or citations.
3. Every factual claim must have a supporting page citation.
4. Clearly distinguish explicitly stated facts from interpretations.
5. Do not present an inference as a proven scientific finding.
6. Do not describe an AI/ML system as clinically reliable,
   validated, or superior unless the paper explicitly supports it.
7. Preserve the limitations and uncertainty mentioned in the paper.
8. If the excerpts do not contain enough information, say so.
9. Use clear, understandable academic language.
10. Do not provide medical advice or treatment recommendations.

Use this response structure:

1. Direct Answer
2. Findings Explicitly Stated in the Paper
3. Reasonable Interpretations (only if supported)
4. Limitations or Missing Information (if relevant)

RESEARCH PAPER EXCERPTS:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # --------------------------------------------------
    # 4. GEMINI API WITH RETRY MECHANISM
    # --------------------------------------------------

    max_retries = 4
    response = None

    for attempt in range(max_retries):

        try:

            print(
                f"\nSending request to Gemini "
                f"(attempt {attempt + 1}/{max_retries})..."
            )

            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            break

        except Exception as e:

            error_message = str(e).upper()

            if "503" in error_message or "UNAVAILABLE" in error_message:

                if attempt < max_retries - 1:

                    wait_time = 2 ** (attempt + 1)

                    print(
                        f"Gemini server is busy. "
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:

                    raise RuntimeError(
                        "Gemini is temporarily unavailable after "
                        "multiple attempts. Please try again later."
                    ) from e

            else:

                raise

    # --------------------------------------------------
    # 5. RETURN GENERATED ANSWER
    # --------------------------------------------------

    if response is None or not response.text:

        raise RuntimeError(
            "Gemini returned an empty response."
        )

    return response.text

