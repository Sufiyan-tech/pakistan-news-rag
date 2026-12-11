
from database.sqlite_db import get_all_articles
from ingestion.chunker import chunk_articles


def main():
    print("Loading articles from SQLite...")

    articles = get_all_articles()

    print("Total articles:", len(articles))

    print("\nChunking articles...")

    chunks = chunk_articles(articles)

    print("Total chunks:", len(chunks))

    if chunks:
        print("\nFirst chunk:")
        print("Article ID:", chunks[0]["article_id"])
        print("Title:", chunks[0]["title"])
        print("Publisher:", chunks[0]["publisher"])
        print("Chunk index:", chunks[0]["chunk_index"])
        print("Text:", chunks[0]["text"])

        print("\nChunk length:", len(chunks[0]["text"]))

    print("\nChunking test completed.")


if __name__ == "__main__":
    main()
