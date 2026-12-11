
from ingestion.cleaner import clean_article, clean_articles


sample_articles = [
    {
        "title": "  Pakistan Economy  ",
        "url": "https://www.dawn.com/news/123456",
        "publisher": "Dawn",
        "published_at": "2026-12-10T10:00:00+05:00",
        "published_date": "2026-12-10",
        "summary": "  Economy   news summary ",
        "content": " Pakistan   economy \n\n is growing. ",
        "collected_at": "2026-12-10T05:00:00+00:00"
    },
    {
        "title": "Business Recorder News",
        "url": "https://www.brecorder.com/news/123456",
        "publisher": "Business Recorder",
        "published_at": "2026-12-10T11:00:00+05:00",
        "published_date": "2026-12-10",
        "summary": None,
        "content": None,
        "collected_at": "2026-12-10T06:00:00+00:00"
    }
]


print("Testing individual article cleaning...")

for article in sample_articles:

    result = clean_article(article)

    print("\nPublisher:", article["publisher"])
    print("Result:", result)


print("\n" + "=" * 50)
print("Testing multiple article cleaning...")

cleaned = clean_articles(sample_articles)

print("Input articles:", len(sample_articles))
print("Valid articles:", len(cleaned))

assert len(cleaned) == 2
assert cleaned[0]["title"] == "Pakistan Economy"
assert cleaned[0]["content"] == "Pakistan economy is growing."
assert cleaned[1]["content"] is None

print("\nAll basic tests passed!")
