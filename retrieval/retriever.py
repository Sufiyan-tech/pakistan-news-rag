from embedding.model import get_embedding_model
from database.chroma_store import search_chunks


def retrieve_news(question, top_k=5):

    # Load embedding model
    embedding_model = get_embedding_model()

    # Search relevant chunks in ChromaDB
    results = search_chunks(
        query=question,
        embedding_model=embedding_model,
        n_results=top_k
    )

    return results