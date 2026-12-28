
from backend.pdfprocessor import extract_text_from_pdf

pages = extract_text_from_pdf("data/rp.pdf")

print("Total pages extracted:", len(pages))

for page in pages:
    print(f"\nPage {page['page']}")
    print(page["text"][:250].replace("\n", " "))

print("\nChecking references removal...")

all_text = "\n".join(page["text"] for page in pages)

if "References" not in all_text:
    print("SUCCESS: References section removed.")
else:
    print("WARNING: References heading still found.")

