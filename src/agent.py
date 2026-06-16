"""
Agente simples que interage com um LLM / RAG.
"""


class SimpleAgent:
    def __init__(self, rag_index=None):
        self.rag_index = rag_index

    def answer(self, query: str) -> str:
        return "Resposta placeholder"
