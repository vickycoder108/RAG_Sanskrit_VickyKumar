from load_docs import load_documents
from preprocess import preprocess_documents
from index_docs import Retriever
from rag_pipeline import RAGPipeline

DATA_PATH = "../data"

def main():
    print("🔹 Loading Sanskrit Documents...")
    documents = load_documents(DATA_PATH)

    print("🔹 Preprocessing Documents...")
    chunks = preprocess_documents(documents)

    print("🔹 Building Retrieval Index...")
    retriever = Retriever()
    retriever.build_index(chunks)

    rag = RAGPipeline(retriever)

    print("\n✅ Sanskrit RAG System Ready (CPU Only)")
    print("Type 'exit' to quit\n")

    while True:
        query = input("📝 Enter Sanskrit Question: ")

        if query.lower() == "exit":
            break

        answer = rag.generate_answer(query)
        print("\n🔎 Answer:\n", answer)
        print("-" * 60)

if __name__ == "__main__":
    main()
