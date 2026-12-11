
import re
from datetime import datetime
from urllib.parse import urlparse


ALLOWED_PUBLISHERS = {
    "Dawn",
    "Business Recorder"
}


def clean_text(text):
    """
    Normalize whitespace in text.
    """

    if not text:
        return ""

    text = str(text)

    # Replace multiple spaces, tabs and newlines
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def validate_url(url):
    """
    Validate article URL.
    """

    if not url:
        return False

    try:
        parsed_url = urlparse(url)

        return (
            parsed_url.scheme in {"http", "https"}
            and bool(parsed_url.netloc)
        )

    except ValueError:
        return False


def validate_published_date(published_date):
    """
    Validate ISO-formatted publication date.
    """

    if not published_date:
        return False

    try:
        datetime.fromisoformat(published_date)
        return True

    except (ValueError, TypeError):
        return False


def clean_article(article):
    """
    Clean and validate one article record.

    Returns:
        Cleaned article dictionary if valid.
        None if required metadata is invalid.
    """

    if not isinstance(article, dict):
        return None

    title = clean_text(article.get("title"))
    url = clean_text(article.get("url"))
    publisher = clean_text(article.get("publisher"))

    published_at = article.get("published_at")
    published_date = article.get("published_date")

    # Validate required metadata
    if not title:
        print("Rejected article: Missing title")
        return None

    if not validate_url(url):
        print("Rejected article: Invalid URL")
        return None

    if publisher not in ALLOWED_PUBLISHERS:
        print("Rejected article: Unknown publisher")
        return None

    if not validate_published_date(published_at):
        print("Rejected article: Invalid publication timestamp")
        return None

    if not validate_published_date(published_date):
        print("Rejected article: Invalid publication date")
        return None

    # Clean optional fields
    summary = clean_text(article.get("summary"))
    content = clean_text(article.get("content"))

    # Return normalized record
    cleaned_article = {
        "title": title,
        "url": url,
        "publisher": publisher,
        "published_at": published_at,
        "published_date": published_date,
        "summary": summary,
        "content": content if content else None,
        "collected_at": article.get("collected_at")
    }

    return cleaned_article


def clean_articles(articles):
    """
    Clean multiple article records.
    """

    cleaned_articles = []

    for article in articles:

        cleaned_article = clean_article(article)

        if cleaned_article is not None:
            cleaned_articles.append(cleaned_article)

    return cleaned_articles
