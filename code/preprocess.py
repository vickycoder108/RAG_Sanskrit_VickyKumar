import re

def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def chunk_text(text, chunk_size=300, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap

    return chunks

def preprocess_documents(documents):
    all_chunks = []

    for doc in documents:
        clean = clean_text(doc)
        chunks = chunk_text(clean)
        all_chunks.extend(chunks)

    return all_chunks
