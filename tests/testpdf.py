
from backend.pdfprocessor import extract_text_from_pdf

pdf_path = "data/rp.pdf"

paper_data = extract_text_from_pdf(pdf_path)

print("PDF processing successful!")
print("Total pages:", len(paper_data))

print("\nFirst page preview:")
print(paper_data[0]["text"][:500])
