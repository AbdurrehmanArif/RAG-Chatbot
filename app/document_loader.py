import pdfplumber 

def load_pdf(file_path: str)-> str:
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + ""

    return text


def load_txt(file_path: str)-> str :
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()
    

