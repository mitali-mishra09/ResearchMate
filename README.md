# ResearchMate – AI-Powered Research Paper Assistant

ResearchMate is an AI-powered research assistant that helps users explore, understand, and retrieve information from scientific research papers using natural-language questions.

It uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information directly from uploaded PDF documents and generate context-aware answers using Large Language Models (LLMs).

ResearchMate uses **Groq as its primary LLM provider and Google Gemini as an automatic fallback**, providing an alternative when the primary provider encounters an API error or service interruption.

Instead of manually searching through lengthy research papers, users can upload documents and ask questions to receive relevant explanations supported by source-page references.

## Project Highlights

- Implemented a modular Retrieval-Augmented Generation (RAG) pipeline using Python.
- Built semantic retrieval using 384-dimensional embeddings.
- Integrated FAISS for efficient vector similarity search.
- Implemented persistent document indexing using SHA-256 file hashing.
- Designed page-aware retrieval to support source verification.
- Integrated multiple LLM providers with automatic fallback handling.
- Configured Groq as the primary provider and Gemini as the fallback.
- Implemented error handling for LLM provider failures.

## Key Features

- **PDF Text Extraction:** Extracts text from research papers using PyMuPDF.
- **Intelligent Text Chunking:** Divides extracted content into manageable chunks with overlapping context.
- **Semantic Embeddings:** Converts text into numerical vector representations using Sentence Transformers.
- **Vector Similarity Search:** Uses FAISS to retrieve the most relevant text chunks.
- **Context-Grounded Answers:** Generates responses using retrieved research-paper content.
- **Dual LLM Integration:** Uses Groq as the primary provider and Gemini as an automatic fallback.
- **Page-Level References:** Displays relevant source excerpts and page information.
- **Multi-PDF Support:** Processes multiple research papers independently.
- **Persistent Vector Storage:** Saves document embeddings and metadata for reuse.
- **Interactive Interface:** Provides a Streamlit-based interface for uploading papers and asking questions.

## System Architecture

ResearchMate follows a modular Retrieval-Augmented Generation architecture.

```mermaid
flowchart TD
    A[Upload Research PDF] --> B[PDF Text Extraction]
    B --> C[Text Cleaning and Processing]
    C --> D[Text Chunking with Overlap]
    D --> E[Sentence Transformer Embeddings]
    E --> F[FAISS Vector Database]

    G[User Question] --> H[Query Embedding]
    H --> I[Similarity Search]
    F --> I

    I --> J[Retrieve Top 5 Relevant Chunks]
    J --> K[Groq LLM - Primary]
    K -->|Success| M[Context-Grounded Answer]
    K -->|Failure| L[Google Gemini - Fallback]
    L --> M
    M --> N[Display Answer and Sources]
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| PDF Processing | PyMuPDF |
| Text Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Numerical Operations | NumPy |
| Primary LLM | Groq API |
| Fallback LLM | Google Gemini API |
| Environment Management | Python dotenv |
| Version Control | Git and GitHub |

## Project Structure

```text
ResearchMate/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── backend/
│   ├── __init__.py
│   ├── pdfprocessor.py
│   ├── textchunker.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── llm.py
│   └── ragpipeline.py
│
└── tests/
    ├── testchunker.py
    ├── testimports.py
    ├── testllm.py
    ├── testpages.py
    ├── testpdf.py
    ├── testrag.py
    └── teststorage.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mitali-mishra09/ResearchMate.git
cd ResearchMate
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root.

Add your API keys:

```env
GROQ_API_KEY=your_groq_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

Get API keys from:

- [Groq Console](https://console.groq.com/keys)
- [Google AI Studio](https://aistudio.google.com/apikey)

**Note:** Groq is the primary provider. Gemini is used automatically when Groq encounters an error. Keep both API keys configured for the complete fallback functionality.

Never upload your actual `.env` file or API keys to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## How ResearchMate Works

### 1. Document Processing
The uploaded research paper is processed using PyMuPDF to extract its textual content.

### 2. Text Chunking
The extracted text is divided into smaller overlapping chunks while retaining page information.

### 3. Embedding Generation
Each text chunk is converted into a 384-dimensional vector using the all-MiniLM-L6-v2 embedding model.

### 4. Vector Storage
The generated embeddings are stored in a FAISS index, enabling efficient similarity-based retrieval.

### 5. Query Processing
When a user submits a question, the system generates a query embedding and compares it with stored document embeddings.

### 6. Context Retrieval
The top five relevant text chunks are retrieved based on semantic similarity.

### 7. Answer Generation
The retrieved content is passed to Groq, which generates an answer grounded in the provided research-paper context.

If Groq encounters an error, the application automatically switches to Google Gemini to generate the response.

### 8. Source Display
The application displays relevant source excerpts and page references to help users verify the generated answers.

## Example Use Cases

Users can ask questions such as:

- What is the main objective of this research paper?
- Explain the methodology used in the study.
- What are the major findings?
- Which machine learning algorithms were discussed?
- What limitations did the authors identify?

## Current Limitations

- Answer generation depends on external LLM API availability and usage quotas.
- Automatic fallback depends on both providers being configured and available.
- The current PDF processing pipeline is designed for PDFs containing extractable text; scanned documents may require OCR.
- Chat history is maintained within the active Streamlit session.
- Answer quality depends on document quality and retrieval relevance.
- Internet connectivity is required for external LLM API-based answer generation.

## Future Improvements

- Integration of OCR for scanned research papers.
- Persistent chat history and user sessions.
- Hybrid search combining semantic and keyword retrieval.
- Support for additional LLM providers and local models.
- Improved retrieval evaluation and response-quality benchmarking.
- Deployment as a cloud-hosted research assistant.

## Author

**Mitali Mishra**

Bioinformatics | Python | Artificial Intelligence | Machine Learning

---

*ResearchMate demonstrates the practical application of Retrieval-Augmented Generation, semantic search, vector databases, and large language models for scientific literature exploration.*