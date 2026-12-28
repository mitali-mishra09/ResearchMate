
from backend.pdfprocessor import extract_text_from_pdf
from backend.textchunker import create_document_chunks

pdf_path = "data/rp.pdf"

# Extract PDF text
paper_data = extract_text_from_pdf(pdf_path)

# Create chunks
document_chunks = create_document_chunks(paper_data)

# Display results
print("Text chunking successful!")

print("Total chunks:", len(document_chunks))

print("\nFirst chunk:")
print(document_chunks[0])

print("\nAverage chunk length:",
      sum(len(chunk["text"]) for chunk in document_chunks)
      / len(document_chunks))
