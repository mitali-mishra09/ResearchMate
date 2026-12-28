
import pymupdf
import re


def extract_text_from_pdf(pdf_path):
    document = pymupdf.open(pdf_path)

    extracted_data = []
    references_found = False

    for page_number, page in enumerate(document):

        text = page.get_text()

        # Detect the beginning of the references section
        lines = text.splitlines()
        filtered_lines = []

        for line in lines:

            if re.match(r"^\s*References\s*$", line, re.IGNORECASE):
                references_found = True
                break

            filtered_lines.append(line)

        # Preserve the content before the References heading
        filtered_text = "\n".join(filtered_lines).strip()

        if filtered_text:
            extracted_data.append({
                "page": page_number + 1,
                "text": filtered_text
            })

        # Stop processing subsequent pages
        if references_found:
            break

    document.close()

    return extracted_data

