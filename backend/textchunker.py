
def create_document_chunks(pages, chunk_size=1000, overlap=200):
    """
    Split extracted PDF text into smaller chunks.

    Args:
        pages: List of dictionaries containing page number and text.
        chunk_size: Maximum number of characters in each chunk.
        overlap: Number of overlapping characters between chunks.

    Returns:
        List of dictionaries containing chunk ID, page number, and text.
    """

    chunks = []
    chunk_id = 1

    step = chunk_size - overlap

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be non-negative and smaller than chunk size.")

    for page_data in pages:

        page_number = page_data["page"]
        text = page_data["text"].strip()

        if not text:
            continue

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            chunks.append({
                "chunk_id": chunk_id,
                "page": page_number,
                "text": chunk_text
            })

            chunk_id += 1

            start += step

    return chunks

