import pdfplumber

def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    return text.strip()


# test
if __name__ == "__main__":
    cv_text = extract_text_from_pdf("E:\\SYNTECXHUB\\JobFit AI\\data\\Mazen_Mohamed_Fayez_CV.pdf")
    print(cv_text[:500])