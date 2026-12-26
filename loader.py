from pypdf import PdfReader

reader = PdfReader('data/mdu-common-ordinance.pdf')


def get_pdf_pages():
    pages = []
    for i,page in enumerate(reader.pages):
        pages.append({
            "page":i+1,
            "text":page.extract_text()
        })
    return pages


