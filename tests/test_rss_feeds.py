
import feedparser

from config.settings import NEWS_SOURCES

for publisher, feed_url in NEWS_SOURCES.items():

    print(f"\n{'=' * 50}")
    print(f"Publisher: {publisher}")
    print(f"Feed URL: {feed_url}")

    feed = feedparser.parse(feed_url)

    print("Feed title:", feed.feed.get("title", "Unknown"))
    print("Total articles:", len(feed.entries))

    if feed.bozo:
        print("Parsing warning:", feed.bozo_exception)

    for entry in feed.entries[:3]:

        print("\nTitle:", entry.get("title"))
        print("URL:", entry.get("link"))
        print("Published:", entry.get("published"))
        print("Summary:", entry.get("summary", "")[:200])
