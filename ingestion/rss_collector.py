
import requests
import feedparser

from bs4 import BeautifulSoup
from datetime import datetime, date, timezone
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

from config.settings import NEWS_SOURCES


PKT = ZoneInfo("Asia/Karachi")


def parse_publication_date(published_string):
    """
    Parse RSS publication date and convert it to Pakistan time.
    """

    if not published_string:
        return None

    try:
        published_datetime = parsedate_to_datetime(published_string)

        if published_datetime.tzinfo is None:
            published_datetime = published_datetime.replace(
                tzinfo=timezone.utc
            )

        return published_datetime.astimezone(PKT)

    except (ValueError, TypeError, OverflowError):
        return None


def clean_summary(summary):
    """
    Remove HTML tags from RSS summary.
    """

    if not summary:
        return ""

    soup = BeautifulSoup(summary, "html.parser")

    return soup.get_text(separator=" ", strip=True)


def collect_feed(publisher, feed_url, target_date=None):
    """
    Collect articles from one RSS feed.

    target_date: Python date object in Pakistan time.
    """

    print(f"\nCollecting from {publisher}")

    try:
        response = requests.get(
            feed_url,
            timeout=20,
            headers={
                "User-Agent": "PakistanNewsResearchRAG/1.0"
            }
        )

        response.raise_for_status()

        feed = feedparser.parse(response.content)

    except requests.RequestException as error:
        print(f"Feed request failed: {error}")
        return []

    if feed.bozo and not feed.entries:
        print("Feed parsing failed:", feed.bozo_exception)
        return []

    articles = []

    for entry in feed.entries:

        title = entry.get("title", "").strip()
        url = entry.get("link", "").strip()

        published_string = (
            entry.get("published")
            or entry.get("updated")
        )

        published_datetime = parse_publication_date(
            published_string
        )

        # Required metadata validation
        if not title or not url or not published_datetime:
            continue

        # Filter by Pakistan publication date
        if (
            target_date is not None
            and published_datetime.date() != target_date
        ):
            continue

        article = {
            "title": title,
            "url": url,
            "publisher": publisher,
            "published_at": published_datetime.isoformat(),
            "published_date": published_datetime.date().isoformat(),
            "summary": clean_summary(entry.get("summary", "")),
            "collected_at": datetime.now(timezone.utc).isoformat()
        }

        articles.append(article)

    return articles


def collect_news(target_date=None):
    """
    Collect news from all configured publishers.
    """

    all_articles = []
    seen_urls = set()

    for publisher, feed_url in NEWS_SOURCES.items():

        articles = collect_feed(
            publisher,
            feed_url,
            target_date
        )

        for article in articles:

            if article["url"] in seen_urls:
                continue

            seen_urls.add(article["url"])
            all_articles.append(article)

    return all_articles


if __name__ == "__main__":

    selected_date = date(2026, 12, 10)

    articles = collect_news(selected_date)

    print("\n" + "=" * 50)
    print("TOTAL ARTICLES:", len(articles))

    for article in articles[:10]:

        print("\nPublisher:", article["publisher"])
        print("Title:", article["title"])
        print("Published:", article["published_at"])
        print("URL:", article["url"])
        print("Summary:", article["summary"][:200])
