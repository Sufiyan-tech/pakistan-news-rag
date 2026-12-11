
import tempfile
from pathlib import Path

from database.sqlite_db import (
    init_db,
    save_article,
    save_articles,
    get_article_by_url,
    get_all_articles,
    get_article_stats
)


# Temporary database for testing
TEST_DB = Path(tempfile.gettempdir()) / "pakistan_news_test.db"

if TEST_DB.exists():
    TEST_DB.unlink()


# Sample Dawn article
dawn_article = {
    "title": "Pakistan Economy",
    "url": "https://www.dawn.com/news/123456",
    "publisher": "Dawn",
    "published_at": "2026-12-10T10:00:00+05:00",
    "published_date": "2026-12-10",
    "summary": "Pakistan economy news",
    "content": "Pakistan economy is showing growth.",
    "collected_at": "2026-12-10T05:00:00+00:00"
}


# Sample Business Recorder article
business_recorder_article = {
    "title": "Business Recorder News",
    "url": "https://www.brecorder.com/news/123456",
    "publisher": "Business Recorder",
    "published_at": "2026-12-10T11:00:00+05:00",
    "published_date": "2026-12-10",
    "summary": None,
    "content": None,
    "collected_at": "2026-12-10T06:00:00+00:00"
}


print("\n1. Initializing database...")

init_db(TEST_DB)


print("\n2. Saving individual Dawn article...")

dawn_id = save_article(dawn_article, TEST_DB)

print("Dawn article ID:", dawn_id)


print("\n3. Saving multiple articles...")

ids = save_articles(
    [business_recorder_article],
    TEST_DB
)

print("Saved article IDs:", ids)


print("\n4. Retrieving Dawn article...")

retrieved = get_article_by_url(
    dawn_article["url"],
    TEST_DB
)

print("Retrieved:", retrieved)

assert retrieved is not None
assert retrieved["content"] == dawn_article["content"]


print("\n5. Checking Business Recorder metadata...")

retrieved_br = get_article_by_url(
    business_recorder_article["url"],
    TEST_DB
)

assert retrieved_br is not None
assert retrieved_br["content"] is None

print("Business Recorder metadata preserved.")


print("\n6. Testing duplicate URL handling...")

updated_article = {
    **dawn_article,
    "title": "Updated Pakistan Economy",
    "content": None,
    "collected_at": "2026-12-10T07:00:00+00:00"
}

updated_id = save_article(updated_article, TEST_DB)

updated_record = get_article_by_url(
    dawn_article["url"],
    TEST_DB
)

assert updated_id == dawn_id
assert updated_record["title"] == "Updated Pakistan Economy"

# Existing full content must not be lost
assert updated_record["content"] == dawn_article["content"]

print("Duplicate URL handled correctly.")
print("Existing full content preserved.")


print("\n7. Retrieving all articles...")

all_articles = get_all_articles(TEST_DB)

print("Total articles:", len(all_articles))

assert len(all_articles) == 2


print("\n8. Database statistics...")

stats = get_article_stats(TEST_DB)

print(stats)

assert stats["total_articles"] == 2
assert stats["articles_with_content"] == 1
assert stats["metadata_only_articles"] == 1


print("\n" + "=" * 50)
print("ALL SQLITE TESTS PASSED!")
print("=" * 50)
