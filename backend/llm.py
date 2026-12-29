
import os
import time

from dotenv import load_dotenv
from google import genai
from groq import Groq


# --------------------------------------------------
# 1. LOAD API KEYS
# --------------------------------------------------

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

gemini_client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY else None
)

groq_client = (
    Groq(api_key=GROQ_API_KEY)
    if GROQ_API_KEY else None
)


# --------------------------------------------------
# 2. RESEARCHMATE PROMPT
# --------------------------------------------------

def create_prompt(question, retrieved_chunks):

    context = ""

    for chunk in retrieved_chunks:
        context += (
            f"\n\n[Page {chunk['page']} | "
            f"Chunk ID: {chunk['chunk_id']}]\n"
            f"{chunk['text']}"
        )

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

    return prompt


# --------------------------------------------------
# 3. GENERATE ANSWER USING GEMINI
# --------------------------------------------------

def generate_with_gemini(prompt):

    if not gemini_client:
        raise RuntimeError("Gemini API key is not configured.")

    max_retries = 4

    for attempt in range(max_retries):

        try:

            print(
                f"Generating answer using Gemini "
                f"(attempt {attempt + 1}/{max_retries})..."
            )

            response = gemini_client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            if not response.text:
                raise RuntimeError("Gemini returned an empty response.")

            return response.text

        except Exception as e:

            error_message = str(e).upper()

            if (
                "503" in error_message
                or "UNAVAILABLE" in error_message
            ) and attempt < max_retries - 1:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Gemini unavailable. Retrying in "
                    f"{wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise


# --------------------------------------------------
# 4. GENERATE ANSWER USING GROQ
# --------------------------------------------------

def generate_with_groq(prompt):

    if not groq_client:
        raise RuntimeError("Groq API key is not configured.")

    print("Generating answer using Groq...")

    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=2048
    )

    answer = response.choices[0].message.content

    if not answer:
        raise RuntimeError("Groq returned an empty response.")

    return answer


# --------------------------------------------------
# 5. MAIN RESEARCHMATE ANSWER FUNCTION
# --------------------------------------------------

def generate_answer(question, retrieved_chunks):

    if not retrieved_chunks:
        return (
            "No relevant information was found "
            "in the research paper."
        )

    prompt = create_prompt(question, retrieved_chunks)

    # Try Groq first (Primary Provider)
    if groq_client:

        try:
            return generate_with_groq(prompt)

        except Exception as e:

            print(f"Groq failed: {e}")

            if not gemini_client:
                raise RuntimeError(
                    "Groq failed and Gemini is not configured."
                ) from e

            print("Switching to Gemini...")

    # Use Gemini as fallback
    if gemini_client:
        return generate_with_gemini(prompt)

    raise RuntimeError(
        "No LLM provider is configured. "
        "Please add a Gemini or Groq API key."
    )
