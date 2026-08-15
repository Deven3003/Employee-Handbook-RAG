from pypdf import PdfReader



#reader = PdfReader(pdf_path)

#print("Number of pages:",len(reader.pages))

#for page_number,page in enumerate(reader.pages):
#    text = page.extract_text()
#
#    print(f"\n---- Page {page_number + 1}")

#    print(text[:500])
def load_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    full_text =""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            full_text += text + "\n"

    return full_text
