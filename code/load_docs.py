import os
import PyPDF2

def load_documents(data_path):
    documents = []

    for file in os.listdir(data_path):
        full_path = os.path.join(data_path, file)

        if file.endswith(".txt"):
            with open(full_path, "r", encoding="utf-8") as f:
                documents.append(f.read())

        elif file.endswith(".pdf"):
            text = ""
            with open(full_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text()
            documents.append(text)

    return documents
