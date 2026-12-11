
import sys
from datetime import date
import time

from ingestion.rss_collector import collect_news
from ingestion.news_scraper import extract_article_content
from ingestion.cleaner import clean_articles
from database.sqlite_db import (
    init_db,
    save_articles,
    get_article_stats
)



def process_articles(articles):
    processed_articles = []
    extraction_success = 0
    extraction_failed = 0
    metadata_only = 0

    dawn_request_count = 0

    for article in articles:
        publisher = article["publisher"]

        if publisher == "Dawn":

            # Wait 3 seconds between Dawn requests
            if dawn_request_count > 0:
                print("Waiting 3 seconds before next Dawn request...")
                time.sleep(3)

            result = extract_article_content(article["url"])
            dawn_request_count += 1

            if result["status"] == "success":
                article["content"] = result["content"]
                extraction_success += 1
            else:
                article["content"] = None
                extraction_failed += 1
                print(f"Extraction failed for: {article['url']}")

        elif publisher == "Business Recorder":
            article["content"] = None
            article["summary"] = None
            metadata_only += 1

        processed_articles.append(article)

    return (
        processed_articles,
        extraction_success,
        extraction_failed,
        metadata_only
    )


def run_pipeline(target_date=None):
    """
    Execute the complete news ingestion pipeline.

    target_date:
        Python date object or None.
        If None, collect the available RSS entries.
    """

    print("\n" + "=" * 60)
    print("PAKISTAN NEWS INGESTION PIPELINE")
    print("=" * 60)

    if target_date:
        print("Target date:", target_date)
    else:
        print("Target date: All available RSS entries")

    # Step 1: Initialize database
    print("\nSTEP 1: Initializing SQLite database...")

    init_db()

    # Step 2: Collect RSS articles
    print("\nSTEP 2: Collecting RSS articles...")

    rss_articles = collect_news(target_date)

    print("RSS articles collected:", len(rss_articles))

    if not rss_articles:
        print("No articles found for the selected date.")

        return {
            "rss_collected": 0,
            "cleaned": 0,
            "saved": 0,
            "extraction_success": 0,
            "extraction_failed": 0,
            "metadata_only": 0,
            "rejected": 0
        }

    # Step 3: Extract article content where applicable
    print("\nSTEP 3: Processing article content...")

    (
        processed_articles,
        extraction_success,
        extraction_failed,
        metadata_only
    ) = process_articles(rss_articles)

    # Step 4: Clean article records
    print("\nSTEP 4: Cleaning articles...")

    cleaned_articles = clean_articles(
        processed_articles
    )

    rejected = (
        len(processed_articles) - len(cleaned_articles)
    )

    print("Valid articles:", len(cleaned_articles))
    print("Rejected articles:", rejected)

    # Step 5: Save records to SQLite
    print("\nSTEP 5: Saving articles to SQLite...")

    saved_ids = save_articles(cleaned_articles)

    print("Article records inserted/updated:", len(saved_ids))

    # Step 6: Display database statistics
    print("\nSTEP 6: Database statistics...")

    database_stats = get_article_stats()

    for key, value in database_stats.items():
        print(f"{key}: {value or 0}")

    # Final report
    report = {
        "rss_collected": len(rss_articles),
        "cleaned": len(cleaned_articles),
        "saved": len(saved_ids),
        "extraction_success": extraction_success,
        "extraction_failed": extraction_failed,
        "metadata_only": metadata_only,
        "rejected": rejected
    }

    print("\n" + "=" * 60)
    print("INGESTION SUMMARY")
    print("=" * 60)

    for key, value in report.items():
        print(f"{key}: {value}")

    print("\nIngestion pipeline completed.")

    return report


if __name__ == "__main__":

    selected_date = None

    if len(sys.argv) > 1:
        try:
            selected_date = date.fromisoformat(
                sys.argv[1]
            )

        except ValueError:
            print("Invalid date format.")
            print("Use: YYYY-MM-DD")
            sys.exit(1)

    run_pipeline(selected_date)
