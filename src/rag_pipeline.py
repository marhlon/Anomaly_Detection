"""
Pipeline simplificado para RAG local.
"""


def build_rag_index(docs):
    """Cria índice a partir de documentos locais."""
    return {i: d for i, d in enumerate(docs)}
