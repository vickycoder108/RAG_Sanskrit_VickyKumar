class RAGPipeline:
    def __init__(self, retriever):
        self.retriever = retriever

    def generate_answer(self, query):
        contexts = self.retriever.retrieve(query, top_k=1)

        if not contexts:
            return "No relevant information found."

        answer = (
            "Relevant Sanskrit Passage:\n\n"
            + contexts[0]
            + "\n\nExplanation:\n"
            "The retrieved passage contains information relevant to the question."
        )

        return answer
