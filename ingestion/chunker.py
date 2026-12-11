
from langchain_text_splitters import RecursiveCharacterTextSplitter


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
    separators=["\n\n", "\n", " ", ""]
)


def chunk_article(article):
    content = article.get("content")

    # Skip metadata-only articles
    if not content:
        return []

    chunks = text_splitter.split_text(content)

    chunk_records = []

    for index, chunk in enumerate(chunks):
        chunk_records.append({
            "article_id": article["article_id"],
            "title": article["title"],
            "publisher": article["publisher"],
            "published_at": article["published_at"],
            "published_date": article["published_date"],
            "url": article["url"],
            "chunk_index": index,
            "text": chunk
        })

    return chunk_records


def chunk_articles(articles):
    all_chunks = []

    for article in articles:
        article_chunks = chunk_article(article)
        all_chunks.extend(article_chunks)

    return all_chunks
