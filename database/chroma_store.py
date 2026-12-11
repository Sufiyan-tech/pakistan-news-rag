
import chromadb

from config.settings import BASE_DIR


CHROMA_DIR = BASE_DIR / "data" / "chroma"
COLLECTION_NAME = "pakistan_news"


def get_collection():
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    return collection


def store_chunks(chunks, embeddings):
    if len(chunks) != len(embeddings):
        raise ValueError(
            "Number of chunks and embeddings must match."
        )

    if not chunks:
        return 0

    collection = get_collection()

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:
        chunk_id = (
            f"article_{chunk['article_id']}"
            f"_chunk_{chunk['chunk_index']}"
        )

        ids.append(chunk_id)
        documents.append(chunk["text"])

        metadatas.append({
            "article_id": int(chunk["article_id"]),
            "title": chunk["title"],
            "publisher": chunk["publisher"],
            "published_at": chunk["published_at"],
            "published_date": chunk["published_date"],
            "url": chunk["url"],
            "chunk_index": int(chunk["chunk_index"])
        })

    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    return len(ids)


def get_collection_count():
    collection = get_collection()
    return collection.count()


def search_chunks(query, embedding_model, n_results=5):
    collection = get_collection()

    if collection.count() == 0:
        return []

    query_embedding = embedding_model.embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, collection.count()),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    search_results = []

    for i in range(len(results["ids"][0])):
        search_results.append({
            "id": results["ids"][0][i],
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return search_results
