
from database.sqlite_db import get_all_articles
from ingestion.chunker import chunk_articles
from embedding.model import get_embedding_model
from database.chroma_store import (
    store_chunks,
    get_collection_count,
    search_chunks
)


def main():
    print("=" * 55)
    print("CHROMADB INTEGRATION TEST")
    print("=" * 55)

    # Step 1: Load articles
    print("\nSTEP 1: Loading articles from SQLite...")

    articles = get_all_articles()

    print("Total articles:", len(articles))

    # Step 2: Generate chunks
    print("\nSTEP 2: Generating chunks...")

    chunks = chunk_articles(articles)

    print("Total chunks:", len(chunks))

    # Step 3: Load embedding model
    print("\nSTEP 3: Loading embedding model...")

    embedding_model = get_embedding_model()

    # Step 4: Generate embeddings
    print("\nSTEP 4: Generating embeddings...")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = embedding_model.embed_documents(texts)

    print("Total embeddings:", len(embeddings))
    print("Vector dimensions:", len(embeddings[0]) if embeddings else 0)

    # Step 5: Store in ChromaDB
    print("\nSTEP 5: Storing chunks in ChromaDB...")

    stored = store_chunks(chunks, embeddings)

    print("Chunks inserted/updated:", stored)

    # Step 6: Verify storage
    print("\nSTEP 6: Checking ChromaDB collection...")

    total_records = get_collection_count()

    print("Total records in ChromaDB:", total_records)

    assert total_records == len(chunks)

    # Step 7: Semantic search
    print("\nSTEP 7: Testing semantic search...")

    question = "What is happening with Pakistan's economy?"

    print("Question:", question)

    results = search_chunks(
        query=question,
        embedding_model=embedding_model,
        n_results=5
    )

    print("\nRetrieved results:")

    for index, result in enumerate(results, start=1):
        print("\nResult:", index)
        print("Article:", result["metadata"]["title"])
        print("Publisher:", result["metadata"]["publisher"])
        print("Distance:", round(result["distance"], 4))
        print("Text:", result["text"][:300])

    assert len(results) > 0

    print("\n" + "=" * 55)
    print("CHROMADB INTEGRATION TEST PASSED!")
    print("=" * 55)


if __name__ == "__main__":
    main()
